from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import httpx
import json

router = APIRouter(prefix="/api/ai", tags=["AI Check"])

class AnswerCheckRequest(BaseModel):
    question: str
    user_answer: str

@router.post("/check-answer")
async def check_answer(data: AnswerCheckRequest):
    # Промпт с четкой инструкцией
    prompt = (
    f"Оцени ответ студента на IT-собеседовании.\n"
    f"Вопрос: {data.question}\n"
    f"Ответ студента: {data.user_answer}\n\n"
    f"Напиши сплошной текст (без списков и markdown). "
    f"В начале укажи оценку от 1 до 10, а затем просто напиши свой комментарий и рекомендации. "
    f"Отвечай ТОЛЬКО на русском языке."
    )

    # Используем эндпоинт без названия модели, передаем все в теле (POST)
    url = "https://text.pollinations.ai/"

    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                url,
                json={
                    "messages": [
                        {"role": "system", "content": "Ты — опытный IT-интервьюер. Отвечай только на русском языке."},
                        {"role": "user", "content": prompt}
                    ],
                    "model": "openai" # Указываем модель в теле, а не в URL
                },
                timeout=60.0
            )
            response.raise_for_status()
            
            # Pollinations возвращает текст
            feedback = response.text
            
            # Очищаем от возможных артефактов JSON, если они есть
            try:
                parsed = json.loads(feedback)
                if isinstance(parsed, dict) and "response" in parsed:
                    feedback = parsed["response"]
            except:
                pass

            if not feedback:
                raise HTTPException(status_code=500, detail="ИИ вернул пустой ответ")
                
            return {"feedback": feedback}
            
        except httpx.TimeoutException:
            raise HTTPException(status_code=504, detail="Нейросеть думала слишком долго. Попробуйте еще раз.")
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Ошибка соединения с ИИ: {str(e)}")
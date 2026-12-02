<template>
  <div class="ai-page">
    <div class="ai-card">
      <h2 class="ai-title">AI-Помощник</h2>
      <p class="ai-subtitle">Задайте вопрос и получите фидбек от нейросети.</p>
      
      <form @submit.prevent="checkAnswer">
        <div class="form-group">
          <label>Вопрос (или тема собеседования)</label>
          <textarea v-model="question" required placeholder="Например: Что такое Python?"></textarea>
        </div>
        
        <div class="form-group">
          <label>Ваш ответ</label>
          <textarea v-model="userAnswer" required placeholder="Введите ваш развернутый ответ..." class="answer-textarea"></textarea>
        </div>
        
        <button type="submit" class="btn-submit" :disabled="loading">
          <span v-if="loading" class="spinner"></span>
          {{ loading ? 'Нейросеть анализирует...' : 'Проверить ответ' }}
        </button>
      </form>

      <!-- Блок с ответом ИИ -->
      <div v-if="feedback" class="feedback-box">
        <h4>Результат проверки:</h4>
        <p class="feedback-text">{{ feedback }}</p>
      </div>
      
      <p v-if="error" class="error-text">{{ error }}</p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

const question = ref('')
const userAnswer = ref('')
const feedback = ref('')
const error = ref('')
const loading = ref(false)

const checkAnswer = async () => {
  feedback.value = ''
  error.value = ''
  loading.value = true
  
  const token = localStorage.getItem('token')

  try {
    const response = await axios.post('http://localhost:8000/api/ai/check-answer', {
      question: question.value,
      user_answer: userAnswer.value
    }, {
      headers: token ? { Authorization: `Bearer ${token}` } : {},
      timeout: 60000 // Ждем до 60 секунд
    })
    
    // Очищаем текст от возможных звездочек, если ИИ их все-таки добавит
    let cleanText = response.data.feedback;
    cleanText = cleanText.replace(/\*\*/g, ''); // Убираем жирный шрифт
    cleanText = cleanText.replace(/\*/g, '');   // Убираем маркеры списков
    
    feedback.value = cleanText
  } catch (err) {
    if (err.code === 'ECONNABORTED') {
      error.value = 'Нейросеть думает слишком долго. Попробуйте еще раз.'
    } else {
      error.value = 'Ошибка при обращении к ИИ. Проверьте подключение.'
    }
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.ai-page {
  display: flex;
  justify-content: center;
  padding: 40px 20px;
  font-family: 'Inter', sans-serif;
  min-height: calc(100vh - 70px);
  background-color: #E0F2FE; /* <-- Вернули голубой фон */
}

.ai-card {
  background: white;
  width: 100%;
  max-width: 700px;
  padding: 40px;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0,0,0,0.05);
  border: 1px solid #E5E7EB;
  height: fit-content;
}

.ai-title {
  font-family: 'Bowlby One', cursive;
  font-size: 2rem;
  margin-top: 0;
  margin-bottom: 10px;
  color: #111827;
  text-align: center;
}

.ai-subtitle {
  text-align: center;
  color: #6B7280;
  margin-bottom: 30px;
  font-size: 1.1rem;
}

.form-group {
  margin-bottom: 20px;
}

.form-group label {
  display: block;
  font-weight: 500;
  margin-bottom: 8px;
  color: #374151;
}

.form-group textarea {
  width: 100%;
  padding: 15px;
  border: 1px solid #D1D5DB;
  border-radius: 8px;
  font-size: 1rem;
  font-family: inherit;
  box-sizing: border-box;
  resize: vertical;
  min-height: 80px;
  transition: border-color 0.2s;
}

.answer-textarea {
  min-height: 150px;
}

.form-group textarea:focus {
  outline: none;
  border-color: #8B5CF6;
  box-shadow: 0 0 0 3px rgba(139, 92, 246, 0.1);
}

.btn-submit {
  width: 100%;
  padding: 16px;
  background-color: #8B5CF6;
  color: white;
  border: none;
  border-radius: 8px;
  font-size: 1.1rem;
  font-weight: 600;
  cursor: pointer;
  transition: background-color 0.2s;
  margin-top: 10px;
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 10px;
}

.btn-submit:hover:not(:disabled) {
  background-color: #7C3AED;
}

.btn-submit:disabled {
  background-color: #A78BFA;
  cursor: not-allowed;
}

/* Анимация загрузки */
.spinner {
  width: 20px;
  height: 20px;
  border: 3px solid rgba(255, 255, 255, 0.3);
  border-radius: 50%;
  border-top-color: #fff;
  animation: spin 1s ease-in-out infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.feedback-box {
  margin-top: 30px;
  padding: 25px;
  background: #F0FDF4;
  border-left: 6px solid #22C55E;
  border-radius: 8px;
}

.feedback-box h4 {
  margin-top: 0;
  color: #166534;
  font-size: 1.2rem;
  margin-bottom: 15px;
}

.feedback-text {
  white-space: pre-wrap; /* Сохраняет переносы строк */
  line-height: 1.6;
  color: #374151;
  font-size: 1.05rem;
}

.error-text {
  color: #EF4444;
  text-align: center;
  margin-top: 15px;
  font-weight: 500;
}
</style>
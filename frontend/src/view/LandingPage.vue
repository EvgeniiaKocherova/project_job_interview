<template>
  <div class="landing-page">
    
    <!-- ШАПКА (Шторка) -->
    <header class="glass-header">
      <div class="header-container">
        <div class="logo">Interview Platform</div>
        <div class="auth-buttons">
          <router-link to="/login" class="btn-login">Вход</router-link>
          <router-link to="/login?tab=register" class="btn-register">Регистрация</router-link>
        </div>
      </div>
    </header>

    <!-- HERO СЕКЦИЯ (Главный экран) -->
    <section class="hero-section">
      <div class="hero-content">
        <span class="badge">Платформа для IT-собеседований</span>
        <h1 class="hero-title">Прокачай свои<br>навыки до идеала</h1>
        <p class="hero-subtitle">
          Проходи тесты по Hard и Soft skills, получай развернутый фидбек от нейросети и следи за своим прогрессом в личном кабинете.
        </p>
        <div class="hero-action">
          <router-link to="/login?tab=register" class="btn-main">Начать</router-link>
        </div>
      </div>
      
      <div class="hero-image-container">
        <div class="image-frame">
          <img src="../assets/first.png" alt="Котик" class="hero-img" />
        </div>
        <p class="image-caption">Готовиться к собеседованию проще,<br>чем листать reels</p>
      </div>
    </section>

    <!-- БАННЕР -->
    <section class="fun-banner-wrapper">
      <div class="fun-banner">
        <p>Даже котики готовятся к собеседованию 🐾</p>
      </div>
    </section>

    <!-- БЛОК "О ПЛАТФОРМЕ" -->
    <section class="about-section">
      <div class="container">
        <div class="about-grid">
          <div class="about-text">
            <h2 class="section-title">О Платформе</h2>
            <p class="about-description">
              Interview Platform — это больше, чем просто сборник вопросов. Это тренажер, который адаптируется под вас. Мы верим, что подготовка к собеседованию должна быть комфортной и понятной. Наша цель — помочь вам найти работу мечты, а не заучить ответы.
            </p>
            <p class="about-description">
              Платформа использует передовые языковые модели для анализа ваших ответов. Вы получаете не просто оценку, а детальный разбор сильных и слабых сторон.
            </p>
            <!-- Кнопка ИИ -->
            <div style="margin-top: 30px;">
              <router-link to="/ai-check" class="btn-ai">
                <span class="ai-icon">✨</span> Проверить ответ нейросетью
              </router-link>
            </div>
          </div>
          <div class="about-stats">
            <div class="stat-box">
              <span class="stat-number">100+</span>
              <span class="stat-label">Вопросов в базе</span>
            </div>
            <div class="stat-box">
              <span class="stat-number">4</span>
              <span class="stat-label">Направления</span>
            </div>
            <div class="stat-box">
              <span class="stat-number">AI</span>
              <span class="stat-label">Проверка ответов</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- БЛОК "КАК ЭТО РАБОТАЕТ" -->
    <section class="how-it-works">
      <div class="container">
        <h2 class="section-title text-center">Как это работает?</h2>
        <div class="steps-grid">
          <div class="step-card">
            <div class="step-content">
              <span class="step-label">ШАГ 01</span>
              <h3>Выбери профессию</h3>
              <p>Backend, Frontend, Аналитика или менеджмент. Мы подготовили вопросы под разные направления.</p>
            </div>
          </div>
          <div class="step-card">
            <div class="step-content">
              <span class="step-label">ШАГ 02</span>
              <h3>Пройди тесты</h3>
              <p>Отвечай на теоретические вопросы и решай практические задачи в удобном формате.</p>
            </div>
          </div>
          <div class="step-card">
            <div class="step-content">
              <span class="step-label">ШАГ 03</span>
              <h3>Получи фидбек</h3>
              <p>Наш ИИ проанализирует твои развернутые ответы и покажет, что ты знаешь отлично, а что стоит повторить.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- БЛОК "ПОЧЕМУ МЫ" -->
    <section class="features-section">
      <div class="container">
        <h2 class="section-title text-center">Почему именно мы?</h2>
        <div class="features-grid">
          <div class="feature-item">
            <div class="feature-icon-badge" style="background: #FEF3C7; color: #D97706;">1</div>
            <div class="feature-text">
              <h4>Реальные вопросы</h4>
              <p>Мы собрали базу вопросов, которые действительно задают на собеседованиях в крупных IT-компаниях.</p>
            </div>
          </div>
          <div class="feature-item">
            <div class="feature-icon-badge" style="background: #E0E7FF; color: #4338CA;">2</div>
            <div class="feature-text">
              <h4>Умная проверка</h4>
              <p>Нейросеть оценивает твои ответы по 10-балльной шкале и дает развернутые рекомендации по темам.</p>
            </div>
          </div>
          <div class="feature-item">
            <div class="feature-icon-badge" style="background: #D1FAE5; color: #047857;">3</div>
            <div class="feature-text">
              <h4>Наглядная статистика</h4>
              <p>В личном кабинете ты видишь свой прогресс. Графики показывают, как растут твои навыки от теста к тесту.</p>
            </div>
          </div>
          <div class="feature-item">
            <div class="feature-icon-badge" style="background: #FCE7F3; color: #BE185D;">4</div>
            <div class="feature-text">
              <h4>Помощь новичкам</h4>
              <p>Платформа подходит как для опытных разработчиков, так и для тех, кто только ищет свою первую работу.</p>
            </div>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<style scoped>
/* --- Базовые настройки --- */
.landing-page {
  font-family: 'Inter', sans-serif;
  color: #1F2937;
  background: linear-gradient(135deg, #E0F2FE 0%, #F3E8FF 100%);
  background-attachment: fixed;
  width: 100%;
  overflow-x: hidden;
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

:global(body) {
  margin: 0;
  padding: 0;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}

.section-title {
  font-family: 'Unbounded', sans-serif;
  font-size: 2.2rem;
  margin-bottom: 40px;
  color: #111827;
  font-weight: 700;
}

.text-center {
  text-align: center;
}

/* --- ШАПКА (Шторка) --- */
.glass-header {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  z-index: 100;
  background: rgba(255, 255, 255, 0.7);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-bottom: 1px solid rgba(255, 255, 255, 0.3);
  box-shadow: 0 4px 30px rgba(0, 0, 0, 0.05);
}

.header-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 15px 20px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.logo {
  font-family: 'Unbounded', sans-serif;
  font-size: 1.5rem;
  font-weight: 800;
  color: #8B5CF6;
  text-decoration: none;
}

.auth-buttons {
  display: flex;
  gap: 15px;
  align-items: center;
}

.btn-login {
  color: #4B5563;
  text-decoration: none;
  font-weight: 500;
  transition: color 0.2s;
}

.btn-login:hover {
  color: #8B5CF6;
}

.btn-register {
  background-color: #8B5CF6;
  color: white;
  padding: 8px 20px;
  border-radius: 8px;
  text-decoration: none;
  font-weight: 600;
  transition: background-color 0.2s, transform 0.2s;
}

.btn-register:hover {
  background-color: #7C3AED;
  transform: translateY(-1px);
}

/* --- HERO СЕКЦИЯ --- */
.hero-section {
  display: flex;
  align-items: center;
  justify-content: space-between;
  max-width: 1200px;
  margin: 0 auto;
  padding: 120px 20px 40px 20px; /* Увеличили верхний отступ для шапки */
  gap: 60px;
}

.hero-content {
  flex: 1;
}

.badge {
  display: inline-block;
  background-color: #FFD166;
  color: #1F2937;
  padding: 8px 16px;
  border-radius: 20px;
  font-size: 0.9rem;
  font-weight: 600;
  margin-bottom: 20px;
}

.hero-title {
  font-family: 'Unbounded', sans-serif;
  font-size: 3.2rem;
  line-height: 1.2;
  margin: 0 0 20px 0;
  color: #111827;
  font-weight: 800;
}

.hero-subtitle {
  font-size: 1.1rem;
  line-height: 1.6;
  color: #4B5563;
  margin-bottom: 40px;
  max-width: 550px;
}

.btn-main {
  display: inline-block;
  background-color: #8B5CF6;
  color: white;
  padding: 16px 40px;
  font-size: 1.1rem;
  font-weight: 600;
  font-family: 'Unbounded', sans-serif;
  text-decoration: none;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(139, 92, 246, 0.4);
  transition: transform 0.2s, box-shadow 0.2s;
}

.btn-main:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(139, 92, 246, 0.6);
}

.hero-image-container {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.image-frame {
  background: white;
  padding: 15px;
  border: 4px solid #111827;
  border-radius: 24px;
  box-shadow: 12px 12px 0px #111827;
  max-width: 400px;
  width: 100%;
}

.hero-img {
  width: 100%;
  height: auto;
  border-radius: 12px;
  display: block;
}

.image-caption {
  margin-top: 30px;
  font-family: 'Inter', sans-serif;
  font-size: 1.1rem;
  font-weight: 600;
  text-align: center;
  color: #111827;
  line-height: 1.4;
}

/* --- БАННЕР --- */
.fun-banner-wrapper {
  display: flex;
  justify-content: center;
  padding: 20px 20px 40px 20px;
}

.fun-banner {
  background-color: #FFD166;
  color: #111827;
  text-align: center;
  padding: 20px 40px;
  transform: rotate(-1deg);
  width: 100%;
  max-width: 800px;
  border: 4px solid #111827;
  box-shadow: 8px 8px 0px #111827;
}

.fun-banner p {
  margin: 0;
  font-family: 'Unbounded', sans-serif;
  font-size: 1.2rem;
  font-weight: 700;
}

/* --- БЛОК "О ПЛАТФОРМЕ" --- */
.about-section {
  background-color: #F3F4F6;
  padding: 80px 0;
}

.about-grid {
  display: flex;
  gap: 60px;
  align-items: center;
}

.about-text {
  flex: 1.5;
}

.about-description {
  font-size: 1.1rem;
  line-height: 1.8;
  color: #4B5563;
  margin-bottom: 20px;
}

.about-stats {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.stat-box {
  background: #FFFFFF;
  padding: 30px;
  border-radius: 16px;
  display: flex;
  flex-direction: column;
  border-left: 6px solid #8B5CF6;
  box-shadow: 0 4px 6px rgba(0,0,0,0.05);
}

.stat-number {
  font-family: 'Unbounded', sans-serif;
  font-size: 2.5rem;
  color: #111827;
  line-height: 1;
  margin-bottom: 5px;
  font-weight: 800;
}

.stat-label {
  font-size: 1rem;
  color: #6B7280;
  font-weight: 500;
}

/* Кнопка ИИ */
.btn-ai {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  background: linear-gradient(135deg, #10B981 0%, #059669 100%);
  color: white;
  padding: 14px 28px;
  font-size: 1rem;
  font-weight: 600;
  text-decoration: none;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(16, 185, 129, 0.4);
  transition: transform 0.2s, box-shadow 0.2s;
}

.btn-ai:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(16, 185, 129, 0.6);
}

.ai-icon {
  font-size: 1.2rem;
}

/* --- БЛОК "КАК ЭТО РАБОТАЕТ" --- */
.how-it-works {
  padding: 80px 0;
}

.steps-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 30px;
}

.step-card {
  background: #FEF9E7;
  border: 4px solid #111827;
  border-radius: 20px;
  box-shadow: 8px 8px 0px #111827;
  padding: 40px 30px;
  transition: transform 0.2s, box-shadow 0.2s;
}

.step-card:hover {
  transform: translate(-2px, -2px);
  box-shadow: 10px 10px 0px #111827;
}

.step-label {
  font-size: 0.85rem;
  font-weight: 700;
  color: #9CA3AF;
  letter-spacing: 1px;
  margin-bottom: 15px;
  display: block;
}

.step-content h3 {
  font-family: 'Unbounded', sans-serif;
  font-size: 1.3rem;
  margin: 0 0 15px 0;
  color: #111827;
  font-weight: 700;
}

.step-content p {
  color: #4B5563;
  line-height: 1.6;
  margin: 0;
}

/* --- БЛОК "ПОЧЕМУ МЫ" --- */
.features-section {
  background-color: #FFFFFF;
  padding: 80px 0;
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
  gap: 30px;
}

.feature-item {
  display: flex;
  gap: 20px;
  background: #F9FAFB;
  padding: 30px;
  border-radius: 16px;
  border: 1px solid #E5E7EB;
}

.feature-icon-badge {
  width: 50px;
  height: 50px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.5rem;
  font-weight: 700;
  flex-shrink: 0;
}

.feature-text h4 {
  font-size: 1.1rem;
  margin: 0 0 10px 0;
  font-family: 'Unbounded', sans-serif;
  color: #111827;
  font-weight: 700;
}

.feature-text p {
  color: #6B7280;
  margin: 0;
  line-height: 1.5;
}
</style>
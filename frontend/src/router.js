import { createRouter, createWebHistory } from 'vue-router'
import Login from './view/Login.vue'
import Profile from './view/Profile.vue'
import ForgotPassword from './view/ForgotPassword.vue'
import ResetPassword from './view/ResetPassword.vue'
import LandingPage from './view/LandingPage.vue' // <--- ДОБАВЬТЕ ВОТ ЭТУ СТРОКУ

const routes = [
  { path: '/', component: LandingPage }, // Теперь Vue знает, что это за компонент
  { path: '/login', component: Login },
  { path: '/profile', component: Profile, meta: { requiresAuth: true } },
  { path: '/forgot-password', component: ForgotPassword },
  { path: '/reset-password', component: ResetPassword }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  const isAuthenticated = !!localStorage.getItem('token'); 
  
  if (to.path === '/login' || to.path === '/') {
    next();
  } 
  else if (!isAuthenticated) {
    next('/login');
  } else {
    next();
  }
});

export default router
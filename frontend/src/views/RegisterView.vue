<template>
  <div class="register">
    <h2>注册</h2>
    <form @submit.prevent="handleRegister">
      <input v-model="form.username" placeholder="用户名" required />
      <input v-model="form.email" type="email" placeholder="邮箱" required />
      <input v-model="form.password" type="password" placeholder="密码" required />
      <input v-model="form.password_confirm" type="password" placeholder="确认密码" required />
      <button type="submit" :disabled="loading">{{ loading ? '注册中...' : '注册' }}</button>
    </form>
    <p>已有账号？<router-link to="/login">登录</router-link></p>
    <p v-if="error" style="color:red">{{ error }}</p>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { authApi } from '@/api/auth'

const router = useRouter()
const form = ref({ username: '', email: '', password: '', password_confirm: '' })
const loading = ref(false)
const error = ref('')

async function handleRegister() {
  loading.value = true
  error.value = ''
  try {
    await authApi.register(form.value)
    router.push('/login')
  } catch (e) {
    error.value = e.response?.data?.username?.[0] || '注册失败，请重试'
  } finally {
    loading.value = false
  }
}
</script>

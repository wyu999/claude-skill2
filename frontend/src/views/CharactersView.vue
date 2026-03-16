<template>
  <div class="characters">
    <h2>我的角色</h2>
    <div v-for="c in characters" :key="c.id" class="card">
      <strong>{{ c.name }}</strong>
      <span>{{ c.personality }}</span>
      <router-link :to="`/chat/${c.id}`">开始对话</router-link>
    </div>
    <p v-if="!characters.length">还没有角色，快去创建吧</p>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import http from '@/api/http'

const characters = ref([])

onMounted(async () => {
  const res = await http.get('/characters/')
  characters.value = res.data.results || res.data
})
</script>

<template>
  <div class="chat-view">
    <div class="chat-header">
      <h2>{{ character?.name || '加载中...' }}</h2>
    </div>

    <div ref="messageListRef" class="message-list">
      <div
        v-for="msg in messages"
        :key="msg.id"
        :class="['message', msg.role]"
      >
        <div class="bubble">{{ msg.content }}</div>
        <span class="time">{{ formatTime(msg.created_at) }}</span>
      </div>
      <div v-if="isLoading" class="message assistant">
        <div class="bubble typing">...</div>
      </div>
    </div>

    <div class="input-area">
      <textarea
        v-model="inputText"
        placeholder="输入消息..."
        rows="2"
        @keydown.enter.prevent="sendMessage"
      />
      <button :disabled="isLoading || !inputText.trim()" @click="sendMessage">
        发送
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue'
import { useRoute } from 'vue-router'
import http from '@/api/http'

const route = useRoute()
const characterId = route.params.characterId

const character = ref(null)
const messages = ref([])
const inputText = ref('')
const isLoading = ref(false)
const messageListRef = ref(null)

async function loadCharacter() {
  const res = await http.get(`/characters/${characterId}/`)
  character.value = res.data
}

async function loadHistory() {
  const res = await http.get(`/chat/${characterId}/history/`)
  messages.value = res.data.data || []
  await scrollToBottom()
}

async function sendMessage() {
  const content = inputText.value.trim()
  if (!content || isLoading.value) return

  messages.value.push({ role: 'user', content, created_at: new Date() })
  inputText.value = ''
  isLoading.value = true
  await scrollToBottom()

  try {
    const res = await http.post(`/chat/${characterId}/message/`, { content })
    messages.value.push({
      role: 'assistant',
      content: res.data.data.reply,
      created_at: new Date(),
    })
  } finally {
    isLoading.value = false
    await scrollToBottom()
  }
}

async function scrollToBottom() {
  await nextTick()
  if (messageListRef.value) {
    messageListRef.value.scrollTop = messageListRef.value.scrollHeight
  }
}

function formatTime(dt) {
  return new Date(dt).toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
}

onMounted(() => {
  loadCharacter()
  loadHistory()
})
</script>

<style scoped>
.chat-view {
  display: flex;
  flex-direction: column;
  height: 100vh;
  max-width: 800px;
  margin: 0 auto;
}
.chat-header {
  padding: 1rem;
  border-bottom: 1px solid #eee;
}
.message-list {
  flex: 1;
  overflow-y: auto;
  padding: 1rem;
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}
.message {
  display: flex;
  flex-direction: column;
}
.message.user {
  align-items: flex-end;
}
.message.assistant {
  align-items: flex-start;
}
.bubble {
  max-width: 70%;
  padding: 0.75rem 1rem;
  border-radius: 1rem;
  background: #f0f0f0;
}
.message.user .bubble {
  background: #007aff;
  color: white;
}
.typing {
  color: #999;
  font-style: italic;
}
.time {
  font-size: 0.75rem;
  color: #999;
  margin-top: 0.25rem;
}
.input-area {
  display: flex;
  gap: 0.5rem;
  padding: 1rem;
  border-top: 1px solid #eee;
}
textarea {
  flex: 1;
  resize: none;
  border: 1px solid #ddd;
  border-radius: 0.5rem;
  padding: 0.5rem;
  font-size: 1rem;
}
button {
  padding: 0.5rem 1.5rem;
  background: #007aff;
  color: white;
  border: none;
  border-radius: 0.5rem;
  cursor: pointer;
}
button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
</style>

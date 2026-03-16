# Vue Frontend Agent Memory

## Project: 虚拟伴侣平台

### Component Conventions

- Always use `<script setup>` (Composition API, no Options API)
- File naming: PascalCase (`ChatView.vue`, `MessageBubble.vue`)
- Import order: vue core → vue-router/pinia → api layer → local components

### State Management (Pinia)

- `stores/auth.js` — JWT tokens, user object, `isAuthenticated` computed
- Tokens stored in `localStorage`: `access_token`, `refresh_token`
- Token refresh handled in `api/http.js` interceptor (401 → refresh → retry)

### API Layer

- `api/http.js` — Axios instance with base URL `/api/v1`, auth header injection, 401 refresh
- `api/auth.js` — login, refresh, register, me, updateProfile
- Never call axios directly in components — always go through `src/api/`

### Router

- Auth guard in `router/index.js`: `requiresAuth` meta → redirect to `/login`
- Guest guard: `requiresGuest` meta → redirect to `/` if already authenticated

### ChatView Specifics

- Messages in reactive `ref([])` array, push new messages directly
- `scrollToBottom()` after every new message (uses `nextTick`)
- `isLoading` shows typing indicator bubble
- Enter key sends message (`@keydown.enter.prevent`)

### Vite Config

- Dev server: port 5173
- Proxy: `/api` → `http://localhost:8000` (no CORS issues in dev)

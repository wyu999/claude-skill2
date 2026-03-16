# LangChain Expert Agent Memory

## Project: 虚拟伴侣平台

### LangChain Conventions (Confirmed)

- Import from `langchain_community.*` for third-party models/embeddings (not deprecated `langchain.*`)
- `ChatTongyi` is in `langchain_community.chat_models.tongyi`
- `DashScopeEmbeddings` is in `langchain_community.embeddings`
- Use `ConversationBufferWindowMemory(k=20)` for short-term (last 20 messages)
- Use FAISS + `memory.py` for long-term RAG memory

### DashScope Models

- Chat: `qwen-turbo` (fast/cheap), `qwen-plus` (balanced), `qwen-max` (best quality)
- Embeddings: `text-embedding-v2` (1536 dims)
- TTS/ASR: Handled separately by `voice-service/` (FastAPI)

### Key Files

- `backend/apps/chat/chains.py` — `build_character_chain(character, conversation_id)`
- `backend/apps/chat/memory.py` — FAISS RAG: `save_messages_to_memory()`, `retrieve_relevant_memories()`, `build_rag_context()`
- FAISS indexes stored at: `backend/data/faiss/<conversation_id>/`

### Patterns

- Always load FAISS with `allow_dangerous_deserialization=True` (local files, safe)
- Character persona driven by `character.system_prompt` field
- For new characters without system_prompt, `_default_system_prompt()` generates one from personality + description
- Chain invocation: `chain.invoke({'input': user_message})`

### Performance Notes

- LLM calls are synchronous; wrap in Celery task for production async
- FAISS similarity search is fast locally; no need for Redis caching
- Rebuild chain per request (stateless API); memory is loaded from DB each time

# 虚拟伴侣平台 - 项目规范

## 项目概述

虚拟伴侣社交平台，支持文字/语音对话、角色管理、社交功能。
同步学习 Claude Code 高级特性：Skills、MCP、Subagent、Hooks。

---

## 技术栈

| 层级 | 技术 | 版本 |
|------|------|------|
| 后端框架 | Django + DRF | Django 5.x, DRF 3.15+ |
| 前端框架 | Vue 3 + Vite | Vue 3.4+, Vite 5+ |
| 数据库 | MySQL | 8.0+ |
| 缓存/消息 | Redis | 7.0+ |
| 认证 | JWT | djangorestframework-simplejwt |
| AI 对话 | LangChain + 通义千问 | langchain 0.2+, dashscope |
| 语音 | 阿里云 DashScope | ASR + TTS |
| WebRTC | Django Channels | channels 4.0+ |
| 异步任务 | Celery | 5.3+ |
| API 文档 | DRF Spectacular | 0.27+ |

---

## 目录结构

```
/Users/wyu/code/claude-skill2/
├── CLAUDE.md                    # 本文件 - 项目规范
├── docker-compose.yml           # 开发环境（MySQL + Redis）
├── README.md
├── backend/                     # Django 后端
│   ├── manage.py
│   ├── requirements.txt
│   ├── config/                  # Django 项目配置
│   │   ├── settings/
│   │   │   ├── base.py
│   │   │   ├── development.py
│   │   │   └── production.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   └── asgi.py
│   └── apps/
│       ├── users/               # 用户认证模块
│       ├── characters/          # 角色管理模块
│       ├── chat/                # 对话模块（LangChain）
│       ├── social/              # 社交功能模块
│       └── voice/               # 语音模块
├── frontend/                    # Vue 3 前端
│   ├── package.json
│   ├── vite.config.js
│   ├── index.html
│   └── src/
│       ├── main.js
│       ├── App.vue
│       ├── router/
│       ├── stores/              # Pinia 状态管理
│       ├── views/
│       ├── components/
│       └── api/                 # axios API 封装
├── voice-service/               # FastAPI 语音微服务
│   ├── main.py
│   ├── requirements.txt
│   └── routers/
└── .claude/
    ├── settings.json            # Hooks + MCP 配置
    └── agents/
        ├── general-assistant.md
        ├── langchain-expert.md
        ├── django-backend.md
        └── vue-frontend.md
```

---

## 代码风格规范

### Python / Django
- **格式化**：Black（行长 88）+ isort
- **Lint**：flake8 / ruff
- **命名**：snake_case（变量/函数），PascalCase（类），UPPER_SNAKE（常量）
- **导入顺序**：stdlib → 第三方 → Django → 本项目
- **模型**：每个 app 独立 models.py，使用 `abstract = True` 基类
- **视图**：优先使用 ViewSet + Router，避免函数视图
- **序列化器**：放在独立 serializers.py，验证逻辑在 `validate_*` 方法

### Vue 3 / JavaScript
- **组合式 API**：全部使用 `<script setup>` 语法
- **格式化**：Prettier（单引号，2空格缩进）
- **状态管理**：Pinia（不使用 Vuex）
- **HTTP 请求**：统一通过 `src/api/` 目录封装 axios
- **组件命名**：PascalCase 文件名，`<MyComponent />` 使用方式
- **CSS**：Scoped styles + Tailwind CSS

### API 设计
- RESTful 风格，版本前缀：`/api/v1/`
- 统一响应格式：
  ```json
  {
    "code": 200,
    "message": "success",
    "data": {}
  }
  ```
- 错误码：4xx 客户端错误，5xx 服务器错误
- 分页：使用 DRF PageNumberPagination，默认 20 条/页

---

## 开发命令速查

### 环境启动
```bash
# 启动 MySQL + Redis
docker-compose up -d

# 启动 Django 后端
cd backend
python manage.py runserver 8000

# 启动 Vue 前端
cd frontend
npm run dev

# 启动语音微服务
cd voice-service
uvicorn main:app --reload --port 8001
```

### Django 常用命令
```bash
# 创建迁移
python manage.py makemigrations

# 执行迁移
python manage.py migrate

# 创建超级用户
python manage.py createsuperuser

# 运行测试
python manage.py test apps/

# Django 系统检查
python manage.py check

# 进入 Django shell
python manage.py shell_plus  # 需要 django-extensions

# 收集静态文件
python manage.py collectstatic
```

### 新建 App 流程
```bash
cd backend
python manage.py startapp <app_name> apps/<app_name>
# 然后在 config/settings/base.py 的 INSTALLED_APPS 中添加 'apps.<app_name>'
```

### 测试
```bash
# 后端单元测试
cd backend && python manage.py test

# 前端测试
cd frontend && npm run test

# 语音服务测试
cd voice-service && pytest
```

### 代码质量
```bash
# Python 格式化
black backend/
isort backend/

# Python lint
ruff check backend/

# 前端格式化
cd frontend && npm run format
```

---

## 环境变量

后端使用 `backend/.env`（不提交到 git）：

```
# Django
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# 数据库
DB_NAME=companion_db
DB_USER=root
DB_PASSWORD=password
DB_HOST=localhost
DB_PORT=3306

# Redis
REDIS_URL=redis://localhost:6379/0

# 阿里云 DashScope
DASHSCOPE_API_KEY=your-api-key

# JWT
JWT_SECRET_KEY=your-jwt-secret
JWT_ACCESS_TOKEN_LIFETIME=60  # minutes
JWT_REFRESH_TOKEN_LIFETIME=7  # days
```

---

## 关键约定

1. **认证**：所有 API 默认需要 JWT 认证，除非显式标注 `permission_classes = [AllowAny]`
2. **软删除**：用户数据使用软删除（`is_deleted` 字段），不物理删除
3. **时间字段**：所有模型包含 `created_at` 和 `updated_at`，使用 `auto_now_add` / `auto_now`
4. **角色隔离**：角色数据属于用户，查询时始终过滤 `owner=request.user`
5. **异步任务**：耗时操作（语音合成、向量化）通过 Celery 异步处理
6. **日志**：使用 Django logging，ERROR 级别以上写入文件，DEBUG 输出到控制台

---

## Claude Code 学习进度

| Phase | 概念 | 状态 |
|-------|------|------|
| 0 | CLAUDE.md | ✅ 完成 |
| 1 | Skills | 🔄 进行中 |
| 2 | Hooks | ⬜ 待开始 |
| 3 | MCP | ⬜ 待开始 |
| 4 | Subagent | ⬜ 待开始 |
| 5 | Agent Memory | ⬜ 待开始 |

# Django Backend Agent Memory

## Project: 虚拟伴侣平台

### Model Conventions

- All models: `created_at` (auto_now_add), `updated_at` (auto_now)
- Soft delete: `is_deleted = BooleanField(default=False)` — never physical delete
- Custom User: `apps.users.User` extends `AbstractUser`
- Foreign keys: always name related_name descriptively

### ViewSet Patterns

```python
def get_queryset(self):
    return Model.objects.filter(owner=self.request.user, is_deleted=False)

def perform_create(self, serializer):
    serializer.save(owner=self.request.user)

def perform_destroy(self, instance):
    instance.is_deleted = True
    instance.save()
```

### URL Structure

- Root: `config/urls.py` — `path('api/v1/', include([...]))`
- App: `apps/<name>/urls.py` — DefaultRouter or manual path()
- Pattern: `/api/v1/<resource>/` for ViewSets, `/api/v1/<resource>/<action>/` for function views

### Settings

- Dev settings module: `config.settings.development`
- DB: MySQL 8 via `mysqlclient`, charset `utf8mb4`
- Cache: `django-redis` at `REDIS_URL`

### App Locations

- `apps/users/` — User model, JWT endpoints
- `apps/characters/` — Character CRUD, gallery endpoint
- `apps/chat/` — Conversation + Message models, LangChain integration
- `apps/social/` — (TBD) Friends, follows
- `apps/voice/` — (TBD) Voice clips

### Migration Workflow

Always run after model changes:
```bash
python manage.py makemigrations <app_name>
python manage.py migrate
python manage.py check
```

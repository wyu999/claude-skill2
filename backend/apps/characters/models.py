from django.db import models
from apps.users.models import User


class Character(models.Model):
    """AI virtual companion character."""

    VISIBILITY_CHOICES = [
        ('private', '仅自己'),
        ('friends', '好友可见'),
        ('public', '公开'),
    ]

    PERSONALITY_CHOICES = [
        ('gentle', '温柔体贴'),
        ('lively', '活泼开朗'),
        ('cool', '冷酷神秘'),
        ('mature', '成熟稳重'),
        ('cute', '可爱萌系'),
    ]

    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='characters', verbose_name='创建者')
    name = models.CharField(max_length=100, verbose_name='角色名称')
    avatar = models.ImageField(upload_to='characters/', null=True, blank=True, verbose_name='头像')
    description = models.TextField(max_length=1000, blank=True, verbose_name='角色描述')
    personality = models.CharField(
        max_length=20,
        choices=PERSONALITY_CHOICES,
        default='gentle',
        verbose_name='性格类型',
    )
    system_prompt = models.TextField(
        blank=True,
        verbose_name='系统提示词',
        help_text='定义角色行为的基础提示词，发送给 LLM',
    )
    visibility = models.CharField(
        max_length=10,
        choices=VISIBILITY_CHOICES,
        default='private',
        verbose_name='可见范围',
    )
    voice_id = models.CharField(max_length=100, blank=True, verbose_name='语音ID（TTS）')
    is_deleted = models.BooleanField(default=False, verbose_name='已删除')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = '角色'
        verbose_name_plural = '角色列表'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['owner', 'is_deleted']),
            models.Index(fields=['visibility']),
        ]

    def __str__(self):
        return f'{self.name} ({self.owner.username})'

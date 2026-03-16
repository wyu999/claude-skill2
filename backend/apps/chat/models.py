from django.db import models
from apps.users.models import User
from apps.characters.models import Character


class Conversation(models.Model):
    """A chat session between a user and a character."""

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='conversations')
    character = models.ForeignKey(Character, on_delete=models.CASCADE, related_name='conversations')
    title = models.CharField(max_length=200, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = '对话会话'
        verbose_name_plural = '对话会话列表'
        ordering = ['-updated_at']
        unique_together = [['user', 'character']]

    def __str__(self):
        return f'{self.user.username} <-> {self.character.name}'


class Message(models.Model):
    """A single message in a conversation."""

    ROLE_CHOICES = [
        ('user', '用户'),
        ('assistant', 'AI助手'),
        ('system', '系统'),
    ]

    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='messages')
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    content = models.TextField()
    tokens_used = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = '消息'
        verbose_name_plural = '消息列表'
        ordering = ['created_at']

    def __str__(self):
        return f'[{self.role}] {self.content[:50]}'

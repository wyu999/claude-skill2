from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Conversation, Message
from apps.characters.models import Character


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def send_message(request, character_id):
    """
    POST /api/v1/chat/<character_id>/message/

    Request body: { "content": "用户消息" }
    Returns: { "code": 200, "data": { "reply": "AI回复" } }
    """
    content = request.data.get('content', '').strip()
    if not content:
        return Response({'code': 400, 'message': '消息不能为空'}, status=status.HTTP_400_BAD_REQUEST)

    try:
        character = Character.objects.get(id=character_id, is_deleted=False)
    except Character.DoesNotExist:
        return Response({'code': 404, 'message': '角色不存在'}, status=status.HTTP_404_NOT_FOUND)

    # Get or create conversation
    conversation, _ = Conversation.objects.get_or_create(
        user=request.user,
        character=character,
    )

    # Save user message
    Message.objects.create(
        conversation=conversation,
        role='user',
        content=content,
    )

    # Build chain and get reply (lazy import so Django starts without langchain)
    from .chains import build_character_chain
    chain = build_character_chain(character, conversation.id)

    # Load history into chain memory
    history_messages = conversation.messages.order_by('created_at')[:40]
    for msg in history_messages:
        if msg.role == 'user':
            chain.memory.chat_memory.add_user_message(msg.content)
        elif msg.role == 'assistant':
            chain.memory.chat_memory.add_ai_message(msg.content)

    result = chain.invoke({'input': content})
    reply = result.get('response', '')

    # Save assistant reply
    Message.objects.create(
        conversation=conversation,
        role='assistant',
        content=reply,
    )

    return Response({
        'code': 200,
        'message': 'success',
        'data': {
            'reply': reply,
            'conversation_id': conversation.id,
        },
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_history(request, character_id):
    """GET /api/v1/chat/<character_id>/history/ - 获取对话历史"""
    try:
        conversation = Conversation.objects.get(user=request.user, character_id=character_id)
    except Conversation.DoesNotExist:
        return Response({'code': 200, 'data': []})

    messages = conversation.messages.values('role', 'content', 'created_at').order_by('created_at')
    return Response({
        'code': 200,
        'message': 'success',
        'data': list(messages),
    })

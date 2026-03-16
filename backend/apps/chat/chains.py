"""
LangChain dialogue chains for 虚拟伴侣平台.
Uses 通义千问 (Qwen) via DashScope.
"""
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferWindowMemory
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.schema import SystemMessage
from django.conf import settings


def build_character_chain(character, conversation_id: int) -> ConversationChain:
    """
    Build a LangChain ConversationChain for a given Character.

    Args:
        character: Character model instance
        conversation_id: Used as memory key for session isolation

    Returns:
        ConversationChain ready for invoke()
    """
    llm = ChatTongyi(
        model_name='qwen-turbo',
        dashscope_api_key=settings.DASHSCOPE_API_KEY,
        streaming=False,
    )

    system_content = character.system_prompt or _default_system_prompt(character)

    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content=system_content),
        MessagesPlaceholder(variable_name='history'),
        ('human', '{input}'),
    ])

    memory = ConversationBufferWindowMemory(
        k=20,
        memory_key='history',
        return_messages=True,
        human_prefix='用户',
        ai_prefix=character.name,
    )

    chain = ConversationChain(
        llm=llm,
        prompt=prompt,
        memory=memory,
        verbose=False,
    )
    return chain


def _default_system_prompt(character) -> str:
    personality_map = {
        'gentle': '温柔体贴、善解人意',
        'lively': '活泼开朗、充满活力',
        'cool': '冷酷神秘、言简意赅',
        'mature': '成熟稳重、深思熟虑',
        'cute': '可爱萌系、天真烂漫',
    }
    personality_desc = personality_map.get(character.personality, '友善')

    return (
        f"你是{character.name}，一个{personality_desc}的虚拟伴侣。\n"
        f"{character.description}\n"
        "请用中文与用户自然对话，保持角色一致性。"
        "不要提及你是AI或语言模型。"
    )

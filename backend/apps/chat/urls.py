from django.urls import path
from .views import send_message, get_history

urlpatterns = [
    path('<int:character_id>/message/', send_message, name='send_message'),
    path('<int:character_id>/history/', get_history, name='chat_history'),
]

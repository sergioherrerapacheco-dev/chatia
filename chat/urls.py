from .api_views import (conversations_json, conversation_detail_json)
from django.urls import path

from .views import (
    chat_home,
    conversation_detail,
    new_conversation,
    send_message,
)

urlpatterns = [

    path('', chat_home, name='chat_home'),

    path('new/', new_conversation, name='new_conversation'),

    path(
        '<int:conversation_id>/',
        conversation_detail,
        name='conversation_detail'
    ),

    path(
        '<int:conversation_id>/send/',
        send_message,
        name='send_message'
    ),
    
    path(
        'api/conversations/',
        conversations_json,
        name='conversations_json'
    ),

    path(
        'api/conversation/<int:conversation_id>/',
        conversation_detail_json,
        name='conversation_detail_json'
    ),
]

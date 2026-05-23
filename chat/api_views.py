from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404

from .models import Conversation


@login_required
def conversations_json(request):

    conversations = Conversation.objects.filter(
        user=request.user
    )

    data = []

    for conversation in conversations:

        data.append({
            'id': conversation.id,
            'title': conversation.title,
        })

    return JsonResponse(data, safe=False)


@login_required
def conversation_detail_json(request, conversation_id):

    conversation = get_object_or_404(
        Conversation,
        id=conversation_id,
        user=request.user
    )

    messages_data = []

    for message in conversation.messages.all():

        messages_data.append({
            'role': message.role,
            'content': message.content,
        })

    data = {
        'id': conversation.id,
        'title': conversation.title,
        'messages': messages_data,
    }

    return JsonResponse(data)
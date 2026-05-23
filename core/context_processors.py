from chat.models import Message


def global_stats(request):

    if request.user.is_authenticated:

        total_messages = Message.objects.filter(
            conversation__user=request.user
        ).count()

        total_conversations = request.user.conversations.count()

    else:

        total_messages = 0
        total_conversations = 0

    return {
        'total_messages': total_messages,
        'total_conversations': total_conversations,
    }



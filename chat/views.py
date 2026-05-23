from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.template.loader import render_to_string
from django.http import HttpResponse

from .services.llm_service import generate_llm_response
from .models import Conversation, Message
from .forms import MessageForm


@login_required
def chat_home(request):

    conversations = Conversation.objects.filter(
        user=request.user
    ).order_by('-updated_at')

    return render(request, 'chat/chat_home.html', {
        'conversations': conversations
    })


@login_required
def conversation_detail(request, conversation_id):

    conversation = get_object_or_404(
        Conversation,
        id=conversation_id,
        user=request.user
    )

    messages = conversation.messages.all().order_by('created_at')

    form = MessageForm()

    return render(request, 'chat/conversation_detail.html', {
        'conversation': conversation,
        'messages': messages,
        'form': form,
    })


@login_required
def new_conversation(request):

    conversation = Conversation.objects.create(
        user=request.user,
        title='Nueva conversación'
    )

    return redirect('conversation_detail', conversation_id=conversation.id)


@login_required
def send_message(request, conversation_id):

    conversation = get_object_or_404(
        Conversation,
        id=conversation_id,
        user=request.user
    )

    if request.method == 'POST':

        form = MessageForm(request.POST)

        if form.is_valid():

            content = form.cleaned_data['content']

            Message.objects.create(
                conversation=conversation,
                role='user',
                content=content
            )
            
            history = []

            conversation_messages = conversation.messages.all().order_by('created_at')

            for message in conversation_messages:

                history.append({
                    "role": message.role,
                    "content": message.content,
                })

            assistant_response = generate_llm_response(history)

            Message.objects.create(
                conversation=conversation,
                role='assistant',
                content=assistant_response
            )
            
            if conversation.title == 'Nueva conversación':
                conversation.title = content[:40]
                conversation.save()

    messages = conversation.messages.all().order_by('created_at')

    html = render_to_string(
        'chat/partials/message_list.html',
        {
            'messages': messages
        },
        request=request
    )

    return HttpResponse(html)

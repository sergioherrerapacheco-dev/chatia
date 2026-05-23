from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

from .models import Conversation, Message


class ChatTests(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username='testuser',
            password='test12345'
        )

        self.client.login(
            username='testuser',
            password='test12345'
        )

    def test_chat_home_loads(self):

        response = self.client.get(reverse('chat_home'))

        self.assertEqual(response.status_code, 200)

    def test_new_conversation(self):

        response = self.client.get(reverse('new_conversation'))

        self.assertEqual(response.status_code, 302)

        self.assertEqual(
            Conversation.objects.count(),
            1
        )

    def test_conversation_detail(self):

        conversation = Conversation.objects.create(
            user=self.user,
            title='Test Chat'
        )

        response = self.client.get(
            reverse(
                'conversation_detail',
                args=[conversation.id]
            )
        )

        self.assertEqual(response.status_code, 200)

    def test_message_creation(self):

        conversation = Conversation.objects.create(
            user=self.user,
            title='Test Chat'
        )

        Message.objects.create(
            conversation=conversation,
            role='user',
            content='Hola'
        )

        self.assertEqual(
            conversation.messages.count(),
            1
        )

    def test_api_conversations(self):

        response = self.client.get(
            '/chat/api/conversations/'
        )

        self.assertEqual(response.status_code, 200)
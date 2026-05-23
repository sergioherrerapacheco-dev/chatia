from django import forms


class MessageForm(forms.Form):

    content = forms.CharField(
        label='',
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 3,
            'placeholder': 'Escribe tu mensaje...',
        })
    )

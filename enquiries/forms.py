from django import forms

from .models import Enquiry


class EnquiryForm(forms.ModelForm):
    """Form for submitting validated enquiries."""

    class Meta:
        model = Enquiry
        fields = ['full_name', 'email', 'organization', 'subject', 'message']
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'Dr. Ananya Sen'}),
            'email': forms.EmailInput(attrs={'placeholder': 'name@organization.com'}),
            'organization': forms.TextInput(attrs={'placeholder': 'Hospital, Pharmacy, or Distributor (optional)'}),
            'subject': forms.TextInput(attrs={'placeholder': 'Product availability or general enquiry'}),
            'message': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Describe your enquiry (minimum 10 characters)...'}),
        }

    def clean_full_name(self):
        name = self.cleaned_data['full_name'].strip()
        if len(name) < 2:
            raise forms.ValidationError('Please enter your full name (at least 2 characters).')
        return name

    def clean_message(self):
        message = self.cleaned_data['message'].strip()
        if len(message) < 10:
            raise forms.ValidationError('Please provide at least 10 characters in your message.')
        return message

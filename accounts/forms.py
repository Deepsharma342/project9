from pathlib import Path
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import UploadedFile

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={"placeholder": "you@example.com", "autocomplete": "email"}))
    first_name = forms.CharField(max_length=150, required=True, widget=forms.TextInput(attrs={"placeholder": "Your first name", "autocomplete": "given-name"}))

    class Meta:
        model = User
        fields = ("username", "first_name", "email", "password1", "password2")
        widgets = {"username": forms.TextInput(attrs={"placeholder": "Choose a username", "autocomplete": "username"})}

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        user.first_name = self.cleaned_data["first_name"]
        if commit:
            user.save()
        return user

class UploadForm(forms.ModelForm):
    class Meta:
        model = UploadedFile
        fields = ("file",)
        widgets = {"file": forms.ClearableFileInput(attrs={"accept": ".pdf,.docx,.txt,.png,.jpg,.jpeg"})}

    def clean_file(self):
        uploaded = self.cleaned_data["file"]
        allowed = {".pdf", ".docx", ".txt", ".png", ".jpg", ".jpeg"}
        if Path(uploaded.name).suffix.lower() not in allowed:
            raise forms.ValidationError("Allowed file types: PDF, DOCX, TXT, PNG, JPG, JPEG.")
        if uploaded.size > 5 * 1024 * 1024:
            raise forms.ValidationError("Maximum file size is 5 MB.")
        return uploaded

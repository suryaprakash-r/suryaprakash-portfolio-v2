
from django import forms
from .models import ContactEnquiry


class ContactEnquiryForm(forms.ModelForm):

    class Meta:
        model = ContactEnquiry

        fields = [
            "name",
            "email",
            "company_name",
            "service",
            "budget",
            "project_details",
        ]

        widgets = {
            "name": forms.TextInput(attrs={
                "placeholder": "Your name",
                "class": "form-input",
            }),

            "email": forms.EmailInput(attrs={
                "placeholder": "Your email address",
                "class": "form-input",
            }),

            "company_name": forms.TextInput(attrs={
                "placeholder": "Company name (optional)",
                "class": "form-input",
            }),

            "service": forms.Select(attrs={
                "class": "form-input",
            }),

            "budget": forms.Select(attrs={
                "class": "form-input",
            }),

            "project_details": forms.Textarea(attrs={
                "placeholder": "Tell me about your project...",
                "class": "form-input",
                "rows": 5,
            }),
        }

    def clean_name(self):
        name = self.cleaned_data["name"].strip()

        if len(name) < 2:
            raise forms.ValidationError(
                "Please enter a valid name."
            )

        return name

    def clean_project_details(self):
        details = self.cleaned_data["project_details"].strip()

        if len(details) < 10:
            raise forms.ValidationError(
                "Please provide at least 10 characters."
            )

        return details

from django import forms


PLATFORM_CHOICES = (
    ("linkedin", "LinkedIn"),
    ("indeed", "Indeed"),
)


class JobRequestForm(forms.Form):
    title = forms.CharField(
        max_length=255,
        widget=forms.TextInput(
            attrs={
                "placeholder": "Senior AI Engineer",
            }
        ),
    )
    source_request = forms.CharField(
        widget=forms.Textarea(
            attrs={
                "rows": 6,
                "placeholder": "Describe the role, goals, hiring context, must-have skills, and tone.",
            }
        )
    )
    platform_targets = forms.MultipleChoiceField(
        choices=PLATFORM_CHOICES,
        required=False,
        widget=forms.CheckboxSelectMultiple,
    )


class JobPostingForm(forms.Form):
    platforms = forms.MultipleChoiceField(
        choices=PLATFORM_CHOICES,
        required=False,
        widget=forms.CheckboxSelectMultiple,
    )

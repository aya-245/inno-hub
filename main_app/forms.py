from django import forms
from .models import Competition, Criteria, Award, Team, Evaluation
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm


# competition
class CompetitionForm(forms.ModelForm):
    class Meta:
        model = Competition
        fields = ['name', 'location', 'latitude', 'longitude', 'start_date', 'description', 'comp_image', 'is_open']

# award
class AwardForm(forms.ModelForm):
    class Meta:
        model = Award
        fields = ['competition_id', 'name', 'team_id']

# user
class SignUpForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = get_user_model()
        fields = ['cpr', 'name', 'email']

class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = get_user_model()
        fields = ["name", "email"]

# team
class TeamForm(forms.ModelForm):
    class Meta:
        model = Team
        fields = ['name', 'project_title', 'project_description', 'members']

# evaluation
class EvaluationForm(forms.ModelForm):
    class Meta:
        model=Evaluation
        fields=['criteria_id','team_id','judge_id','rating']
        widgets = {
            'rating': forms.NumberInput(attrs={'min': 0}),
        }


# critera
class CriteriaForm(forms.ModelForm):
    class Meta:
        model=Criteria
        fields=['criteria','max_rating']
        widgets = {
            'criteria': forms.TextInput(attrs={'placeholder': 'e.g., Innovation & Design'}),
            'max_rating': forms.NumberInput(attrs={'min': 1}),
        }
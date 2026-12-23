from django import forms
from .models import Competition, Criteria, Award, Team, Evaluation, CustomUser
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError

# competition
class CompetitionForm(forms.ModelForm):

    comp_Admin = forms.ModelChoiceField(
        queryset=CustomUser.objects.filter(
            role=CustomUser.Roles.COMPADMIN,
            accepted=True
        ),
        required=False,
        label='Assign Competition Admin'
    )

    class Meta:
        model = Competition
        fields = [
            'name',
            'location',
            'location_url',
            'start_date',
            'end_date',
            'description',
            'comp_image',
            'comp_status',
            'organizing_company',
        ]
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
            'location_url': forms.URLInput(attrs={'placeholder': 'https://maps.google.com/...'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')
        if start_date and end_date and end_date < start_date:
            raise ValidationError('End date cannot be earlier than start date.')
        return cleaned_data
# award
class AwardForm(forms.ModelForm):
    class Meta:
        model = Award
        fields = ['name']
        labels = {
            'name': 'Award Name',
        }
        help_texts = {
            'name': 'Visible on team certificates and public leaderboard.'
        }
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'e.g., Best Innovation Award'}),
        }

class AsignWiningTeam(forms.ModelForm):
    class Meta:
        model = Award
        fields = ['team_id']
        labels = {
            'team_id': 'Team',
        }
        help_texts = {
            'team_id': 'The team receiving this award.',
        }

# user
class SignUpForm(UserCreationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['role'].choices = [
            (value, label)
            for value, label in CustomUser.Roles.choices
            if value != CustomUser.Roles.ADMIN
        ]

    class Meta(UserCreationForm.Meta):
        model = get_user_model()
        fields = ['cpr', 'name', 'email', 'role']

    def clean_role(self):
        role = self.cleaned_data['role']
        if role == CustomUser.Roles.ADMIN:
            raise ValidationError('This role is not available.')
        return role
    

class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = get_user_model()
        fields = ['name', 'email']
    

# team
class TeamForm(forms.ModelForm):
    class Meta:
        model = Team
        fields = ['name', 'project_title', 'project_description']

class AddMemberForm(forms.Form):
    cpr = forms.CharField(max_length=9, label='CPR')

    def __init__(self, *args, team, **kwargs):
        super().__init__(*args, **kwargs)
        self.team = team

    def clean_cpr(self):
        cpr = self.cleaned_data['cpr']
        try:
            self.member = get_user_model().objects.get(cpr=cpr)
        except get_user_model().DoesNotExist:
            raise ValidationError('No user found with this CPR.')
        if self.team.members.filter(pk=self.member.pk).exists():
            raise ValidationError('This user is already in the team.')
        return cpr

class AssignJudgeForm(forms.Form):
    
    judge = forms.ModelChoiceField(queryset=get_user_model().objects.none())

    def __init__(self, *args, team, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['judge'].queryset = get_user_model().objects.filter(
            role=CustomUser.Roles.JUDGE, accepted=True
        ).exclude(pk__in=team.assigned_judges.values('pk'))

class AssignBoothForm(forms.ModelForm):
    class Meta:
        model = Team
        fields = ['booth_number']
        labels = {
            'booth_number': 'Booth Number',
        }
        help_texts = {
            'booth_number': 'The booth assigned to this team.',
        }

    def clean_booth_number(self):
        number = self.cleaned_data['booth_number']
        if number is None: 
            return number
        taken = Team.objects.filter(
            competition_id=self.instance.competition_id, booth_number=number
        ).exclude(pk=self.instance.pk)
        if taken.exists():
            raise ValidationError('This booth number is already taken.')
        return number

# evaluation
class EvaluationForm(forms.ModelForm):
    class Meta:
        model=Evaluation
        fields=['criteria_id','rating']
        widgets = {
            'rating': forms.NumberInput(attrs={'min': 0}),
        }

    def clean(self):
        cleaned = super().clean()
        criteria = cleaned.get('criteria_id')
        rating = cleaned.get('rating')

        if criteria and rating is not None and rating > criteria.max_rating:
            self.add_error('rating', f'The maximum rating is {criteria.max_rating}.')

        if criteria and Evaluation.objects.filter(
            team_id=self.instance.team_id,
            judge_id=self.instance.judge_id,
            criteria_id=criteria,
        ).exists():
            raise ValidationError('You have already rated this criteria for this team.')
        return cleaned

# critera
class CriteriaForm(forms.ModelForm):
    class Meta:
        model=Criteria
        fields=['criteria','max_rating']
        widgets = {
            'criteria': forms.TextInput(attrs={'placeholder': 'e.g., Innovation & Design'}),
            'max_rating': forms.NumberInput(attrs={'min': 1}),
        }
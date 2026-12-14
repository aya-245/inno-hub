from django.db import models
from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
from django.contrib.auth.models import AbstractUser
from django.contrib.auth import get_user_model

# Create your models here.
class CustomUser(AbstractUser):
    class Roles(models.TextChoices):
        ADMIN = "Admin", "Admin"
        JUDGE = "Judge", "Judge"
        COMPADMIN = "CompAdmin", "CompAdmin"
        TEAMLEAD = "TeamLead", "TeamLead"
        PARTICIPANT = "Participant", "Participant"

    cpr = models.CharField("CPR", max_length=9, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.PARTICIPANT)
    accepted = models.BooleanField(default=False)

    username = None
    USERNAME_FIELD = "cpr"

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'custom_user'


class Criteria(models.Model):
    criteria = models.TextField()
    max_rating = models.PositiveIntegerField()

    def __str__(self):
        return self.criteria

    def __repr__(self):
        return f'The criteria is {self.criteria} with a max reting of {self.max_rating}'

    class Meta:
        db_table = 'criteria'


class Competition(models.Model):
    name = models.CharField(max_length=150)
    location = models.CharField(max_length=150)
    latitude = models.IntegerField(validators=[
        MaxValueValidator(90),
        MinValueValidator(-90)
    ])
    longitude = models.IntegerField(validators=[
        MaxValueValidator(180),
        MinValueValidator(-180)
    ])
    start_date = models.DateField()
    description = models.TextField()
    comp_image =  models.ImageField(upload_to='book_covers/', blank=True, null=True)
    is_open = models.BooleanField()
    comp_Admin = models.ForeignKey(get_user_model(), on_delete=models.SET_NULL, null=True, related_name='competitions_created')

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'competition'


class Team(models.Model):
    name = models.CharField(max_length=100)
    number_of_members = models.PositiveIntegerField()
    leader = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name='teams_lead')
    competition_id = models.ForeignKey(Competition, on_delete=models.CASCADE, related_name='competition_teams')
    project_title = models.CharField(max_length=100)
    project_description = models.TextField()
    accepeted = models.BooleanField(default=False)
    total_points = models.PositiveIntegerField()
    booth_number = models.PositiveIntegerField()

    def __str__(self):
        return self.name

    def __repr__(self):
        return f'{self.name} in {self.competition_id.name}'

    class Meta:
        db_table = 'team'


class Member(models.Model):
    pk = models.CompositePrimaryKey("team_id", "member_id")
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='members')
    member = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='teams')

    def __str__(self):
        return self.member.name

    def __repr__(self):
        return f'{self.member.name} is a member of {self.team.name} team'

    class Meta:
        db_table = 'member'


class Award(models.Model):
    competition_id = models.ForeignKey(Competition, on_delete=models.CASCADE, related_name='awards')
    name = models.CharField(max_length=150)
    team_id = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='awards')

    def __str__(self):
        return self.name

    def __repr__(self):
        return f'{self.name} award given to {self.team_id.name} in {self.competition_id.name}'

    class Meta:
        db_table = 'award'


class Evaluation(models.Model):
    criteria_id = models.ForeignKey(Criteria, on_delete=models.SET_NULL, null=True, related_name='evaluations')
    team_id = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='evaluations')
    judge_id = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name='evaluations')
    rating = models.PositiveIntegerField()

    class Meta:
        db_table = 'evaluation'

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
        PARTICIPANT = "Participant", "Participant"

    cpr = models.CharField("CPR", max_length=9, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.PARTICIPANT)
    accepted = models.BooleanField(default=False)

    username = None
    USERNAME_FIELD = 'cpr'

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
    class Status(models.TextChoices):
        OPEN = "Open", "Open"
        PENDING = "Pending", "Pending"
        CLOSED = "Closed", "Closed"

    name = models.CharField(max_length=150)
    location = models.CharField(max_length=150)
    latitude = models.IntegerField(validators=[
        MaxValueValidator(90),
        MinValueValidator(-90)
    ],null=True)
    longitude = models.IntegerField(validators=[
        MaxValueValidator(180),
        MinValueValidator(-180)
    ], null=True)
    start_date = models.DateField()
    description = models.TextField()
    comp_image =  models.ImageField(upload_to='event_images/', blank=True, null=True)
    comp_status = models.CharField(max_length=50, choices=Status.choices, default=Status.OPEN)
    comp_Admin = models.ForeignKey(get_user_model(), on_delete=models.SET_NULL, null=True, related_name='competitions_created')

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'competition'


class Team(models.Model):
    class Status(models.TextChoices):
        OPEN = "Accepted", "Accepted"
        PENDING = "Pending", "Pending"
        CLOSED = "Rejected", "Rejected"
    name = models.CharField(max_length=100)
    number_of_members = models.PositiveIntegerField(default=0)
    leader = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='teams_lead')
    members = models.ManyToManyField(CustomUser, through='Member', related_name='teams', blank=True)
    competition_id = models.ForeignKey(Competition, on_delete=models.CASCADE, related_name='competition_teams')
    project_title = models.CharField(max_length=100)
    project_description = models.TextField()
    accepeted_status = models.CharField(max_length=50, choices=Status.choices, default=Status.PENDING)
    total_points = models.PositiveIntegerField(default=0)
    booth_number = models.PositiveIntegerField(null=True, blank=True)
    assigned_judges = models.ManyToManyField(get_user_model(), related_name='assigned_teams', blank=True)


    def __str__(self):
        return self.name

    def __repr__(self):
        return f'{self.name} in {self.competition_id.name}'

    class Meta:
        db_table = 'team'


class Member(models.Model):
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='memberships')
    member = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='memberships')

    def __str__(self):
        return self.member.name

    def __repr__(self):
        return f'{self.member.name} is a member of {self.team.name} team'

    class Meta:
        db_table = 'member'
        constraints = [
            models.UniqueConstraint(fields=['team', 'member'], name='unique_team_member')
        ]


class Award(models.Model):
    competition_id = models.ForeignKey(Competition, on_delete=models.CASCADE, related_name='awards')
    name = models.CharField(max_length=150)
    team_id = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='awards', null=True)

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
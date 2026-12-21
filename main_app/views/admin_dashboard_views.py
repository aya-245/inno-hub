from django.views.generic import TemplateView
from django.views import View
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth import get_user_model
from django.contrib import messages


from ..models import Competition, Team, Member, Award, Criteria, Evaluation

User = get_user_model()


class AdminDashboardView(LoginRequiredMixin, UserPassesTestMixin, TemplateView):
    template_name = 'dashboards/admin_dashboard.html'

    def test_func(self):
        return (
            self.request.user.is_superuser or
            self.request.user.role == User.Roles.ADMIN
        )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)

        # all users
        users = User.objects.filter(
        role__in=[
            User.Roles.JUDGE,
            User.Roles.COMPADMIN
            ]
        )



        # all competitions
        competitions = Competition.objects.all().order_by('-start_date')

        # all teams
        teams = Team.objects.select_related(
            'competition_id', 'leader'
        ).prefetch_related(
            'members', 'assigned_judges'
        )


        # pending requests
        pending_users = users.filter(accepted=False)
        pending_teams = teams.filter(accepeted_status='pending')

        # all evaluations
        evaluations = Evaluation.objects.select_related(
            'team_id', 'judge_id', 'criteria_id'
        )

        # all awards
        awards = Award.objects.select_related(
            'competition_id', 'team_id'
        )

        # pending role requests
        pending_role_requests = User.objects.filter(
            role__in=[
                User.Roles.JUDGE,
                User.Roles.COMPADMIN
            ],
            accepted=False
        ).order_by('-date_joined')

        # user counts
        ctx['users'] = users
        ctx['users_count'] = users.count()
        ctx['participants_count'] = users.filter(
            role=User.Roles.PARTICIPANT
        ).count()
        ctx['judges_count'] = users.filter(
            role=User.Roles.JUDGE
        ).count()
        ctx['comp_admins_count'] = users.filter(
            role=User.Roles.COMPADMIN
        ).count()
        ctx['admins_count'] = users.filter(
            role=User.Roles.ADMIN
        ).count()

        # competition counts
        ctx['competitions'] = competitions
        ctx['competitions_count'] = competitions.count()
        ctx['open_competitions_count'] = competitions.filter(
            comp_status = 'Pending'
        ).count()

        # team and project counts
        ctx['teams'] = teams
        ctx['teams_count'] = teams.count()
        ctx['pending_teams'] = pending_teams
        ctx['pending_teams_count'] = pending_teams.count()

        # pending user requests
        ctx['pending_users'] = pending_users
        ctx['pending_users_count'] = pending_users.count()

        # evaluations
        ctx['evaluations'] = evaluations
        ctx['evaluations_count'] = evaluations.count()

        # criteria
        ctx['criteria'] = Criteria.objects.all()
        ctx['criteria_count'] = Criteria.objects.count()

        # awards
        ctx['awards'] = awards
        ctx['awards_count'] = awards.count()

        # members
        ctx['members_count'] = Member.objects.count()

        # pending role requests
        ctx['pending_role_requests'] = pending_role_requests
        ctx['pending_role_requests_count'] = pending_role_requests.count()

        return ctx

class ApproveRoleRequestView(LoginRequiredMixin, UserPassesTestMixin, View):

    def test_func(self):
        return (
            self.request.user.is_superuser or
            self.request.user.role == User.Roles.ADMIN
        )

    def post(self, request, user_id):
        user = get_object_or_404(
            User,
            id=user_id,
            role__in=[
                User.Roles.JUDGE,
                User.Roles.COMPADMIN
            ],
            accepted=False
        )

        user.accepted = True
        user.save()

        messages.success(
            request,
            f'{user.name} has been approved as {user.role}.'
        )

        return redirect('admin_dashboard')

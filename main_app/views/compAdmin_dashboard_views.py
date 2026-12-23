from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth import get_user_model
from django.views import View
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages

from ..models import Competition, Team, Award

User = get_user_model()

class CompetitionAdminDashboardView(LoginRequiredMixin, UserPassesTestMixin, TemplateView):
    template_name = 'dashboards/compAdmin_dashboard.html'

    def test_func(self):
        return (
            self.request.user.is_superuser or
            self.request.user.role == User.Roles.ADMIN or
            (
                self.request.user.role == User.Roles.COMPADMIN
                and self.request.user.accepted
            )
        )
    
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)

        if (
            self.request.user.is_superuser or
            self.request.user.role == User.Roles.ADMIN
        ):
            competitions = Competition.objects.all()
        else:
            competitions = Competition.objects.filter(
                comp_Admin=self.request.user
        )
        
        # get teams belonging to this competition
        teams = Team.objects.filter(
            competition_id__in=competitions
        )

        # get pending project ideas
        pending_projects = teams.filter(accepeted_status=Team.Status.PENDING)

        # stats
        ctx['competitions'] = competitions
        ctx['competitions_count'] = competitions.count()
        ctx['open_competitions_count'] = competitions.filter(comp_status=Competition.Status.OPEN).count()
        ctx['teams_count'] = teams.count()
        ctx['awards_count'] = Award.objects.filter(competition_id__in=competitions).count()

        ctx['pending_projects'] = pending_projects[:5]
        ctx['pending_projects_count'] = pending_projects.count()

        return ctx


class ApproveProjectView(LoginRequiredMixin, UserPassesTestMixin, View):

    def test_func(self):
        return (
            self.request.user.is_superuser or
            self.request.user.role == User.Roles.ADMIN or
            (
                self.request.user.role == User.Roles.COMPADMIN
                and self.request.user.accepted
            )
        )

    def post(self, request, team_id):

        if request.user.role == User.Roles.ADMIN:
            team = get_object_or_404(
                Team,
                id=team_id,
                accepeted_status=Team.Status.PENDING
            )
        else:
            team = get_object_or_404(
                Team,
                id=team_id,
                competition_id__comp_Admin=request.user,
                accepeted_status=Team.Status.PENDING
            )

        team.accepeted_status = Team.Status.OPEN
        team.save()

        messages.success(
            request,
            f'{team.project_title} has been approved!'
        )

        return redirect(request.META.get('HTTP_REFERER', '/'))


        
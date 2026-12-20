from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth import get_user_model

from ..models import Competition, Team, Award

User = get_user_model()

class CompetitionAdminDashboardView(LoginRequiredMixin, UserPassesTestMixin, TemplateView):
    template_name = 'dashboards/compAdmin_dashboard.html'

    def test_func(self):
        return(
            self.request.user.is_superuser or self.request.user.role in [
                User.Roles.ADMIN,
                User.Roles.COMPADMIN
            ]
        )
    
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)

        # getting competitions created by this admin
        competitions = Competition.objects.filter(
            comp_Admin=self.request.user
        ).order_by('-start_date')

        # get teams belonging to this competition
        teams = Team.objects.filter(
            competition_id__in=competitions
        )

        # get pending project ideas
        pending_projects = teams.filter(accepeted_status=False)

        # get pending judges
        pending_judges = User.objects.filter(
            role=User.Roles.JUDGE,
            accepeted_status=False
        )

        # stats
        ctx['competitions'] = competitions
        ctx['competitions_count'] = competitions.count()
        ctx['open_competitions_count'] = competitions.filter(is_open=True).count()

        ctx['teams_count'] = teams.count()
        ctx['awards'] = Award.objects.filter(competition_id__in=competitions).count()

        ctx['pending_projects'] = pending_projects[:5]
        ctx['pending_projects_count'] = pending_projects.count()

        ctx['pending_judges'] = pending_judges[:5]
        ctx['pending_judges_count'] = pending_judges.count()

        return ctx


    
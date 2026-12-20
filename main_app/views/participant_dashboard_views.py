from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth import get_user_model
from django.db.models import Q

from ..models import Team, Competition

User = get_user_model()


class ParticipantDashboardView( TemplateView):
    template_name = 'dashboards/participant_dashboard.html'

    def test_func(self):
        return (
            self.request.user.is_superuser or
            self.request.user.role == User.Roles.PARTICIPANT
        )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)

        competition_id = self.kwargs['competition_id']

        teams = Team.objects.filter(
            Q(leader=self.request.user) |
            Q(members=self.request.user),
            competition_id=competition_id
        ).select_related(
            'competition_id', 'leader'
        ).prefetch_related(
            'members', 'awards'
        ).distinct()

        ctx['teams'] = teams
        ctx['competition'] = Competition.objects.get(id=competition_id)
        ctx['teams_count'] = teams.count()

        return ctx
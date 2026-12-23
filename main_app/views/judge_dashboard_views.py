from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth import get_user_model

from ..models import Team, Evaluation, Criteria

User = get_user_model()


class JudgeDashboardView(LoginRequiredMixin, UserPassesTestMixin, TemplateView):
    template_name = 'dashboards/judge_dashboard.html'

    def test_func(self):
        return (
            self.request.user.is_superuser or
            self.request.user.role == User.Roles.JUDGE and self.request.user.accepted
        )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)

        # Get accepted teams assigned to this judge
        assigned_teams = Team.objects.filter(
            assigned_judges=self.request.user,
            accepeted_status=Team.Status.OPEN
        ).select_related(
            'competition_id', 'leader'
        ).distinct()

        # Get evaluations submitted by this judge
        evaluations = Evaluation.objects.filter(
            judge_id=self.request.user
        ).select_related('team_id', 'criteria_id')

        # Get IDs of teams already evaluated
        evaluated_team_ids = evaluations.values_list(
            'team_id', flat=True
        ).distinct()

        # Get teams that still need evaluation
        pending_teams = assigned_teams.exclude(
            id__in=evaluated_team_ids
        )

        # Get evaluation criteria
        criteria = Criteria.objects.all()

        ctx['assigned_teams'] = assigned_teams
        ctx['assigned_teams_count'] = assigned_teams.count()

        ctx['evaluations'] = evaluations
        ctx['evaluations_count'] = evaluations.count()

        ctx['evaluated_team_ids'] = evaluated_team_ids

        ctx['pending_teams'] = pending_teams
        ctx['pending_teams_count'] = pending_teams.count()

        ctx['criteria'] = criteria

        return ctx

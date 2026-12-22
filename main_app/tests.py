from types import SimpleNamespace
from unittest.mock import patch

from django.test import RequestFactory, SimpleTestCase
from django.urls import reverse

from .views.participant_dashboard_views import ParticipantDashboardView


class ParticipantDashboardViewTests(SimpleTestCase):
    def test_generic_dashboard_does_not_require_a_competition_id(self):
        request = RequestFactory().get(reverse('participant_dashboard'))
        request.user = SimpleNamespace()
        view = ParticipantDashboardView()
        view.setup(request)

        with patch('main_app.views.participant_dashboard_views.Team.objects.filter') as filter_teams:
            queryset = filter_teams.return_value
            queryset.select_related.return_value.prefetch_related.return_value.distinct.return_value = queryset
            queryset.count.return_value = 0

            context = view.get_context_data()

        self.assertIsNone(context['competition'])
        self.assertEqual(context['teams_count'], 0)
        self.assertNotIn('competition_id', filter_teams.call_args.kwargs)

    def test_competition_dashboard_route_accepts_a_competition_id(self):
        self.assertEqual(
            reverse('participant_competition_dashboard', args=[42]),
            '/dashboard/competitions/42/participant/',
        )

from types import SimpleNamespace
from unittest.mock import Mock, patch

from django.test import RequestFactory, SimpleTestCase
from django.urls import reverse

from .views.participant_dashboard_views import ParticipantDashboardView
from .views.teams_views import AddMemberView, AssignJudgeView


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


class AssignJudgeViewTests(SimpleTestCase):
    def setUp(self):
        self.request = RequestFactory().post('/teams/42/judges/add/', {'judge': '7'})
        self.request.user = SimpleNamespace(is_authenticated=True, role='Admin')
        self.view = AssignJudgeView()
        self.view.setup(self.request, team_id=42)

    def test_valid_assignment_adds_judge_and_redirects(self):
        team = Mock(pk=42)
        judge = Mock()
        form = Mock()
        form.is_valid.return_value = True
        form.cleaned_data = {'judge': judge}

        with patch('main_app.views.teams_views.Team.objects.get', return_value=team):
            with patch('main_app.views.teams_views.AssignJudgeForm', return_value=form):
                response = self.view.post(self.request, team_id=42)

        team.assigned_judges.add.assert_called_once_with(judge)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, '/teams/42/')

    def test_invalid_assignment_renders_bound_form(self):
        team = Mock(pk=42)
        form = Mock()
        form.is_valid.return_value = False
        response = object()

        with patch('main_app.views.teams_views.Team.objects.get', return_value=team):
            with patch('main_app.views.teams_views.AssignJudgeForm', return_value=form):
                with patch('main_app.views.teams_views.AssignBoothForm'):
                    with patch('main_app.views.teams_views.AddMemberForm'):
                        with patch('main_app.views.teams_views.render', return_value=response) as render:
                            result = self.view.post(self.request, team_id=42)

        self.assertIs(result, response)
        self.assertEqual(render.call_args.args[1], 'teams/team_details.html')
        self.assertIs(render.call_args.args[2]['judge_form'], form)


class AddMemberViewTests(SimpleTestCase):
    def setUp(self):
        self.request = RequestFactory().post('/teams/42/members/add', {'cpr': 'incorrect'})
        self.request.user = SimpleNamespace(is_authenticated=True)
        self.view = AddMemberView()
        self.view.setup(self.request, team_id=42)
        self.view.team = Mock(pk=42)

    def test_invalid_cpr_renders_team_details_with_dialog_open(self):
        form = Mock()
        response = object()

        with patch('main_app.views.teams_views.AssignJudgeForm'):
            with patch('main_app.views.teams_views.AssignBoothForm'):
                with patch('main_app.views.teams_views.render', return_value=response) as render:
                    result = self.view.form_invalid(form)

        self.assertIs(result, response)
        self.assertEqual(render.call_args.args[1], 'teams/team_details.html')
        self.assertIs(render.call_args.args[2]['add_member_form'], form)
        self.assertTrue(render.call_args.args[2]['open_add_member_dialog'])

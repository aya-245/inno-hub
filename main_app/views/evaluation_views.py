from ..models import Evaluation, CustomUser, Competition, Team, Criteria
from ..forms import EvaluationForm
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from functools import cached_property
from django.shortcuts import get_object_or_404

from django.db.models import Avg
from django.db.models.functions import Round

# Calculate points
def calculate_team_points(team):
    evaluations = Evaluation.objects.filter(team_id=team)
    result = evaluations.aggregate(
        points=Round(Avg('rating', default=0), 2)
    )
    team.total_points = int(result['points'])
    team.save(update_fields=['total_points'])

class EvaluationAccessMixin(LoginRequiredMixin):
    model = Evaluation

    def get_queryset(self):
        evaluations = super().get_queryset()
        user = self.request.user

        if user.role == CustomUser.Roles.ADMIN: 
            return evaluations
        if user.role == CustomUser.Roles.COMPADMIN:
            return evaluations.filter(team_id__competition_id__comp_Admin=user)
        if user.role == CustomUser.Roles.JUDGE:
            return evaluations.filter(judge_id=user)
        return evaluations.none()
                    

class EvaluationCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Evaluation
    template_name='evaluation/evaluation_form.html'
    form_class= EvaluationForm
    success_url='/evaluations'

    @cached_property
    def team(self):
        return get_object_or_404(Team, pk=self.kwargs['team_id'])

    def form_valid(self, form):
        form.instance.judge_id = self.request.user
        form.instance.team_id = Team.objects.get(id=self.kwargs['team_id'])
        calculate_team_points(form.instance.team_id)
        return super().form_valid(form)

    def test_func(self):
        user = self.request.user
        return user.role == CustomUser.Roles.ADMIN or (
            user.role == CustomUser.Roles.JUDGE and user.accepted
        )

class EvaluationListView(EvaluationAccessMixin, ListView):
    model=Evaluation
    template_name='evaluation/evaluation_list.html'
    context_object_name = 'evaluations'

class CompetitionEvaluationListView(LoginRequiredMixin, ListView):
    model=Evaluation
    template_name='evaluation/evaluation_list.html'
    context_object_name = 'evaluations'

    def get_queryset(self):
        evaluations = super().get_queryset()
        comp = Competition.objects.get(id=self.kwargs['competition_id'])
        return evaluations.filter(team_id__competition_id=comp)

class EvaluationDetailView(EvaluationAccessMixin, DetailView):
    model = Evaluation
    template_name = 'evaluation/evaluation_details.html'
    context_object_name = 'evaluation'
    pk_url_kwarg = 'evaluation_id'

class EvaluationUpdateView(UpdateView):
    model = Evaluation
    template_name = 'evaluation/evaluation_form.html'
    form_class = EvaluationForm
    success_url = '/evaluations/'
    pk_url_kwarg = 'evaluation_id'

    def get_queryset(self):
        return super().get_queryset().filter(
            judge_id=self.request.user
        )


class EvaluationDeleteView(DeleteView):
    model= Evaluation
    success_url='/evaluations/'
    pk_url_kwarg='evaluation_id'

    def get_queryset(self):
        return super().get_queryset().filter(
            judge_id=self.request.user
        )


class TeamEvaluationListView(EvaluationAccessMixin, ListView):
    model=Evaluation
    template_name='evaluation/evaluation_list.html'
    context_object_name = 'evaluations'

    def get_queryset(self):
        evaluations = super().get_queryset()
        team = Team.objects.get(id=self.kwargs['team_id'])
        return evaluations.filter(team_id = team)

    def get_context_data(self, **kwargs) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['is_team'] = True
        context['team_id'] = self.kwargs['team_id']
        return context
    
    
from django.views.generic import (CreateView, ListView, UpdateView, DeleteView)
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Q

from ..models import Award, CustomUser, Competition
from ..forms import AwardForm, AsignWiningTeam

# create award
class AwardCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Award
    template_name = 'awards/award_form.html'
    form_class = AwardForm

    def test_func(self):
        return self.request.user.role in (CustomUser.Roles.COMPADMIN, CustomUser.Roles.ADMIN) and self.request.user.accepted

    def form_valid(self, form):
        form.instance.competition_id = Competition.objects.get(id=self.kwargs['competition_id'])
        return super().form_valid(form)

    def get_success_url(self):
        return f'/competitions/{self.object.competition_id.pk}/'

# get all awards
class AwardListView(ListView):
    model = Award
    template_name = 'awards/award_list.html'
    context_object_name = 'awards'

    def get_queryset(self):
        awards = super().get_queryset()
        comp = Competition.objects.get(id=self.kwargs['competition_id'])
        return awards.filter(competition_id = comp)

# update award
class AwardUpdateView(LoginRequiredMixin, UpdateView):
    model = Award
    template_name = 'awards/award_form.html'
    form_class = AwardForm
    pk_url_kwarg = 'award_id'

    def get_queryset(self):
        return super().get_queryset().filter(
            competition_id__comp_Admin=self.request.user
        )

    def get_success_url(self):
        return f'/competitions/{self.object.competition_id.id}/'
        

# delete award
class AwardDeleteView(LoginRequiredMixin, DeleteView):
    model = Award
    pk_url_kwarg = 'award_id'
    http_method_names = ['post']

    def get_queryset(self):
        return super().get_queryset().filter(
            competition_id__comp_Admin=self.request.user
        )

    def get_success_url(self):
        return f'/competitions/{self.object.competition_id.id}/'

class AssignWiningTeam(LoginRequiredMixin, UpdateView):
    model = Award
    template_name = 'awards/award_team.html'
    form_class = AsignWiningTeam
    pk_url_kwarg = 'award_id'

    def get_queryset(self):
        return super().get_queryset().filter(
            competition_id__comp_Admin=self.request.user
        )

    def get_success_url(self):
        return f'/competitions/{self.object.competition_id.id}/'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['name'] = self.object.name
        return context
    
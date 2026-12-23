from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from ..models import Criteria, CustomUser, Competition
from ..forms import CriteriaForm
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView

class CriteriaCreateView(CreateView):
    model = Criteria
    template_name='criteria/criteria_form.html'
    form_class= CriteriaForm

    def get_queryset(self):
        criteria = super().get_queryset()
        if self.request.user.role == CustomUser.Roles.ADMIN:
            return criteria
        return criteria.filter(competition_id__comp_Admin=self.request.user)

    def form_valid(self, form):
        form.instance.competition_id = Competition.objects.get(id=self.kwargs['competition_id'])
        return super().form_valid(form)
    
    def get_success_url(self):
        return f'/competitions/{self.object.competition_id.pk}/'
    

class CriteriaListView(LoginRequiredMixin, ListView):
    model=Criteria
    template_name='criteria/criteria_list.html'
    context_object_name = 'criteria'
    queryset = Criteria.objects.all()

    def get_queryset(self):
        criteria = super().get_queryset()
        comp = Competition.objects.get(id=self.kwargs['competition_id'])
        return criteria.filter(competition_id = comp)
    

class CriteriaDetailView(LoginRequiredMixin, DetailView):
    model = Criteria
    template_name = 'criteria/criteria_details.html'
    context_object_name = 'criteria'
    pk_url_kwarg = 'criteria_id'


class CriteriaUpdateView(LoginRequiredMixin, UpdateView):
    model = Criteria
    template_name = 'criteria/criteria_form.html'
    form_class = CriteriaForm
    pk_url_kwarg = 'criteria_id'

    def get_queryset(self):
        criteria = super().get_queryset()
        if self.request.user.role == CustomUser.Roles.ADMIN:
            return criteria
        return criteria.filter(competition_id__comp_Admin=self.request.user)

    def get_success_url(self):
        return f'/competitions/{self.object.competition_id.pk}/'

class CriteriaDeleteView(LoginRequiredMixin, DeleteView):
    model= Criteria
    pk_url_kwarg='criteria_id'

    def get_queryset(self):
        criteria = super().get_queryset()
        if self.request.user.role == CustomUser.Roles.ADMIN:
            return criteria
        return criteria.filter(competition_id__comp_Admin=self.request.user)

    def get_success_url(self):
        return f'/competitions/{self.object.competition_id.pk}/'
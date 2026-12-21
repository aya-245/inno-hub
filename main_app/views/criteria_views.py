from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from ..models import Criteria, CustomUser, Competition
from ..forms import CriteriaForm
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView

class CriteriaCreateView(UserPassesTestMixin, CreateView):
    model = Criteria
    template_name='criteria/criteria_form.html'
    form_class= CriteriaForm
    success_url='/criteria'    

    def test_func(self):
        return self.request.user.role == CustomUser.Roles.ADMIN and self.request.user.accepted

    def form_valid(self, form):
        form.instance.competition_id = Competition.objects.get(id=self.kwargs['competition_id'])
        return super().form_valid(form)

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


class CriteriaUpdateView(UserPassesTestMixin, LoginRequiredMixin, UpdateView):
    model = Criteria
    template_name = 'criteria/criteria_form.html'
    form_class = CriteriaForm
    success_url = "/criteria/"
    pk_url_kwarg = 'criteria_id'

    def test_func(self):
        return self.request.user.role == CustomUser.Roles.ADMIN and self.request.user.accepted

class CriteriaDeleteView(UserPassesTestMixin, LoginRequiredMixin, DeleteView):
    model= Criteria
    success_url='/criteria/'
    pk_url_kwarg='criteria_id'

    def test_func(self):
        return self.request.user.role == CustomUser.Roles.ADMIN and self.request.user.accepted
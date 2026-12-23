from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from ..models import Competition, CustomUser, Award, Criteria
from ..forms import CompetitionForm

# create competition
class CompetitionCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Competition
    template_name = 'competitions/competitions_form.html'
    form_class = CompetitionForm
    success_url = '/competitions/'

    def test_func(self):
        user = self.request.user
        return user.role == CustomUser.Roles.ADMIN or (
            user.role == CustomUser.Roles.COMPADMIN and user.accepted
        )

    def form_valid(self, form):
        if self.request.user.role == CustomUser.Roles.COMPADMIN:
            form.instance.comp_Admin = self.request.user

        return super().form_valid(form)

# read competitions
class CompetitionListView(ListView):
    model = Competition
    template_name = 'competitions/competitions_list.html'
    context_object_name = 'competitions'

    def get_queryset(self):
        query = self.request.GET.get('q', '')
        competitions = super().get_queryset()
        if query:
            return competitions.filter(name__icontains = query)
        return competitions

# read one competition
class CompetitionDetailView(DetailView):
    model = Competition
    template_name = 'competitions/competitions_details.html'
    context_object_name = 'competition'
    pk_url_kwarg = 'competition_id'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['awards'] = Award.objects.filter(competition_id=self.kwargs['competition_id'])
        context['criteria'] = Criteria.objects.filter(competition_id=self.kwargs['competition_id'])
        return context

# update competition
class CompetitionUpdateView(LoginRequiredMixin, UpdateView):
    model = Competition
    template_name = 'competitions/competitions_form.html'
    form_class = CompetitionForm
    success_url = '/competitions/'
    pk_url_kwarg = 'competition_id'

    def get_queryset(self):
        qs = super().get_queryset()
        if self.request.user.role == CustomUser.Roles.ADMIN:
            return qs
        return qs.filter(comp_Admin=self.request.user)

# delete competition
class CompetitionDeleteView(LoginRequiredMixin, DeleteView):
    model = Competition
    success_url = '/competitions/'
    pk_url_kwarg = 'competition_id'
    http_method_names = ['post']

    def get_queryset(self):
        qs = super().get_queryset()
        if self.request.user.role == CustomUser.Roles.ADMIN:
            return qs
        return qs.filter(comp_Admin=self.request.user)
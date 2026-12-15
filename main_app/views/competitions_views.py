from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin

from ..models import Competition
from ..forms import CompetitionForm

# create competition
class CompetitionCreateView(LoginRequiredMixin, CreateView):
    model = Competition
    template_name = 'competitions/competitions_form.html'
    form_class = CompetitionForm
    success_url = '/competitions/'

    def form_valid(self, form):
        form.instance.comp_Admin = self.request.user
        return super().form_valid(form)
    
# read competitions
class CompetitionListView(ListView):
    model = Competition
    template_name = 'competitions/competitions_list.html'
    context_object_name = 'competitions'

# read one competition
class CompetitionDetailView(DetailView):
    model = Competition
    template_name = 'competitions/competitions_details.html'
    context_object_name = 'competition'
    pk_url_kwarg = 'competition_id'

# update competition
class CompetitionUpdateView(LoginRequiredMixin, UpdateView):
    model = Competition
    template_name = 'competitions/competitions_form.html'
    form_class = CompetitionForm
    success_url = '/competitions/'
    pk_url_kwarg = 'competition_id'

# delete competition
class CompetitionDeleteView(LoginRequiredMixin, DeleteView):
    model = Competition
    success_url = '/competitions/'
    pk_url_kwarg = 'competition_id'
    http_method_names = ['post']

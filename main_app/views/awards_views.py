from django.views.generic import (CreateView, ListView, UpdateView, DeleteView)
from django.contrib.auth.mixins import LoginRequiredMixin
from ..models import Award
from ..forms import AwardForm

# create award
class AwardCreateView(LoginRequiredMixin, CreateView):
    model = Award
    template_name = 'awards/award_form.html'
    form_class = AwardForm
    success_url = '/awards/'

# get all awards
class AwardListView(ListView):
    model = Award
    template_name = 'awards/award_list.html'
    context_object_name = 'awards'

# update award
class AwardUpdateView(LoginRequiredMixin, UpdateView):
    model = Award
    template_name = 'awards/award_form.html'
    form_class = AwardForm
    success_url = '/awards/'
    pk_url_kwarg = 'award_id'

# delete award
class AwardDeleteView(LoginRequiredMixin, DeleteView):
    model = Award
    success_url = '/awards/'
    pk_url_kwarg = 'award_id'
    http_method_names = ['post']
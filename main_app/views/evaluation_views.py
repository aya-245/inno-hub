from ..models import Evaluation
from ..forms import EvaluationForm

from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView

class EvaluationCreateView(CreateView):
    model = Evaluation
    template_name='evaluation/evaluation_form.html'
    form_class= EvaluationForm
    success_url='/evaluations'




class EvaluationListView(ListView):
    model=Evaluation
    template_name='evaluation/evaluation_list.html'
    context_object_name = 'evaluations'
    queryset = Evaluation.objects.all()




class EvaluationDetailView(DetailView):
    model = Evaluation
    template_name = 'evaluation/evaluation_details.html'
    context_object_name = 'evaluation'
    pk_url_kwarg = 'evaluation_id'





class EvaluationUpdateView(UpdateView):
    model = Evaluation
    template_name = 'evaluation/evaluation_form.html'
    form_class = EvaluationForm
    success_url = "/evaluations/"
    pk_url_kwarg = 'evaluation_id'

class EvaluationDeleteView(DeleteView):
    model= Evaluation
    success_url='/evaluations/'
    pk_url_kwarg='evaluation_id'
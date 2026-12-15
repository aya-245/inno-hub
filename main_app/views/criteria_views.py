
from ..models import Criteria
from ..forms import CriteriaForm
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView

class CriteriaCreateView(CreateView):
    model = Criteria
    template_name='criteria/criteria_form.html'
    form_class= CriteriaForm
    success_url='/criteria'




class CriteriaListView(ListView):
    model=Criteria
    template_name='criteria/criteria_list.html'
    context_object_name = 'criteria'
    queryset = Criteria.objects.all()




class CriteriaDetailView(DetailView):
    model = Criteria
    template_name = 'criteria/criteria_details.html'
    context_object_name = 'criteria'
    pk_url_kwarg = 'criteria_id'





class CriteriaUpdateView(UpdateView):
    model = Criteria
    template_name = 'criteria/criteria_form.html'
    form_class = CriteriaForm
    success_url = "/criteria/"
    pk_url_kwarg = 'criteria_id'

class CriteriaDeleteView(DeleteView):
    model= Criteria
    success_url='/criteria/'
    pk_url_kwarg='criteria_id'
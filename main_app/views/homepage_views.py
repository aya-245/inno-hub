from django.views.generic import TemplateView
from ..models import Competition


class HomePageView(TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)

        ctx['open_competitions'] = Competition.objects.filter(
            comp_status=Competition.Status.OPEN
        ).order_by('start_date')

        ctx['in_progress_competitions'] = Competition.objects.filter(
            comp_status=Competition.Status.PENDING
        ).order_by('start_date')

        ctx['closed_competitions'] = Competition.objects.filter(
            comp_status=Competition.Status.CLOSED
        ).order_by('-start_date')

        return ctx

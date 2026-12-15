from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from django.db.models import Q

from ..models import Team, CustomUser
from ..forms import TeamForm


class TeamAccessMixin(LoginRequiredMixin):
    model = Team

    def get_queryset(self):
        teams = super().get_queryset()
        user = self.request.user

        if user.role in (CustomUser.Roles.ADMIN, CustomUser.Roles.COMPADMIN):
            return teams
        return teams.filter(Q(leader=user) | Q(members=user)).distinct()

# read
class TeamListView(TeamAccessMixin, ListView):
    model = Team
    template_name = 'teams/team_list.html'
    context_object_name = 'teams'  

class TeamDetailsView(TeamAccessMixin, DetailView):
    model = Team
    template_name = 'teams/team_detail.html'
    pk_url_kwarg = 'team_id'
    context_object_name = 'team'

    
# create
class CreateTeamView(LoginRequiredMixin, UserPassesTestMixin, CreateView):    
    model = Team
    form_class = TeamForm
    template_name = 'teams/team_form.html'

    def form_valid(self, form):
        form.instance.competition_id = self.kwargs["competition_id"]
        form.instance.leader = self.request.user
        form.instance.status = "pending"

        response = super().form_valid(form)

        self.object.members.add(self.object.leader)
        self.object.number_of_members = self.object.members.count()
        self.object.save(update_fields=["number_of_members"])
        return response

    def get_success_url(self):
        return f'/teams/{self.object.pk}/'


# update
class UpdateTeamView(LoginRequiredMixin, UpdateView):
    model = Team
    form_class = TeamForm
    template_name = 'teams/team_form.html'
    pk_url_kwarg = 'team_id'

    def get_queryset(self):
        return super().get_queryset().filter(leader=self.request.user)

    def form_valid(self, form):
        response = super().form_valid(form)

        self.object.members.add(self.object.leader)
        self.object.number_of_members = self.object.members.count()
        self.object.save(update_fields=["number_of_members"])
        return response

    def get_success_url(self):
        return f'/teams/{self.object.pk}/'
    
# delete
class DeleteTeamView(LoginRequiredMixin, DeleteView):
    model = Team
    pk_url_kwarg = 'team_id'
    success_url = '/teams'

    def get_queryset(self):
        return super().get_queryset().filter(leader=self.request.user)
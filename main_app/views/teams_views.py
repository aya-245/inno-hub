from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from django.db.models import Q
from django.views.generic import FormView
from django.shortcuts import get_object_or_404, redirect, render
from django.views import View
from functools import cached_property

from ..models import Team, CustomUser, Competition
from ..forms import TeamForm, AddMemberForm, AssignJudgeForm, AssignBoothForm


class TeamAccessMixin(LoginRequiredMixin):
    model = Team

    def get_queryset(self):
        teams = super().get_queryset()
        user = self.request.user

        if user.role in (CustomUser.Roles.ADMIN, CustomUser.Roles.COMPADMIN):
            return teams
        if user.role == CustomUser.Roles.JUDGE:
            return teams.filter(assigned_judges=user)
        return teams.filter(Q(leader=user) | Q(members=user)).distinct()

# read
class TeamListView(TeamAccessMixin, ListView):
    model = Team
    template_name = 'teams/team_list.html'
    context_object_name = 'teams'  

    def get_queryset(self):
        query = self.request.GET.get('q', '')
        teams= super().get_queryset()
        if query:
            return teams.filter(name__icontains = query)
        return teams

class TeamDetailsView(TeamAccessMixin, DetailView):
    model = Team
    template_name = 'teams/team_details.html'
    pk_url_kwarg = 'team_id'
    context_object_name = 'team'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['judge_form'] = AssignJudgeForm(team=self.object)
        context['booth_form'] = AssignBoothForm()
        context['add_member_form'] = AddMemberForm(team=self.object)
        return context

    
# create
class CreateTeamView(LoginRequiredMixin, UserPassesTestMixin, CreateView):    
    model = Team
    form_class = TeamForm
    template_name = 'teams/team_form.html'

    def test_func(self):
        comp = Competition.objects.get(id=self.kwargs['competition_id'])
        return comp.comp_status == Competition.Status.OPEN

    def form_valid(self, form):
        form.instance.competition_id = Competition.objects.get(id=self.kwargs['competition_id'])
        form.instance.leader = self.request.user
        form.instance.accepeted_status = Team.Status.PENDING

        response = super().form_valid(form)

        self.object.members.add(self.object.leader)
        self.object.number_of_members = self.object.members.count()
        self.object.save(update_fields=['number_of_members'])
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
        self.object.save(update_fields=['number_of_members'])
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

# member management
class AddMemberView(LoginRequiredMixin, FormView):
    form_class = AddMemberForm
    template_name = 'teams/add_member.html'

    @cached_property
    def team(self):
        return get_object_or_404(Team, pk=self.kwargs['team_id'], leader=self.request.user)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['team'] = self.team
        return kwargs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['team'] = self.team
        return context

    def form_valid(self, form):
        self.team.members.add(form.member)
        self.team.number_of_members = self.team.members.count()
        self.team.save(update_fields=['number_of_members'])
        return redirect(f'/teams/{self.team.id}/')

    def form_invalid(self, form):
        return render(self.request, 'teams/team_details.html', {
            'team': self.team,
            'judge_form': AssignJudgeForm(team=self.team),
            'booth_form': AssignBoothForm(),
            'add_member_form': form,
            'open_add_member_dialog': True,
        })


class RemoveMemberView(LoginRequiredMixin, View):
    def post(self, request, team_id, member_id):
        team = get_object_or_404(Team, pk=team_id, leader=request.user)
        if member_id != team.leader_id:
            team.members.remove(member_id)
            team.number_of_members = team.members.count()
            team.save(update_fields=['number_of_members'])
        return redirect(f'/teams/{team.id}/')


# accepting/rejecting team
class AcceptTeam(LoginRequiredMixin, View):
    def test_func(self):
        team = Team.objects.get(id=self.kwargs['team_id'])
        return( self.request.user.role == CustomUser.Roles.COMPADMIN 
            and self.request.user == team.competition_id.comp_Admin
        )
    
    def post(self):
        team = Team.objects.get(id=self.kwargs['team_id'])
        team.accepeted_status = Team.Status.OPEN
        team.save(update_fields=['accepeted_status'])
        return redirect(f'/teams/{team.id}/')

class RejectTeam(LoginRequiredMixin, View):
    def test_func(self):
        team = Team.objects.get(id=self.kwargs['team_id'])
        return( self.request.user.role == CustomUser.Roles.COMPADMIN 
            and self.request.user == team.competition_id.comp_Admin
        )

    def post(self):
        team = Team.objects.get(id=self.kwargs['team_id'])
        team.accepeted_status = Team.Status.CLOSED
        team.save(update_fields=['accepeted_status'])
        return redirect('/teams/{team.id}/')

# assigning to teams 
class AssignJudgeView(LoginRequiredMixin, UserPassesTestMixin, View):
    def test_func(self):
        user = self.request.user
        team = Team.objects.get(id=self.kwargs['team_id'])
        return user.role == CustomUser.Roles.ADMIN or (
            user.role == CustomUser.Roles.COMPADMIN
            and team.competition_id.comp_Admin_id == user.pk
        )

    def post(self, request, team_id):
        team = Team.objects.get(id=self.kwargs['team_id'])
        form = AssignJudgeForm(request.POST, team=team)
        if form.is_valid():
            team.assigned_judges.add(form.cleaned_data['judge'])
            return redirect(f'/teams/{team.pk}/')

        return render(request, 'teams/team_details.html', {
            'team': team,
            'judge_form': form,
            'booth_form': AssignBoothForm(),
            'add_member_form': AddMemberForm(team=team),
        })


class RemoveJudgeView(AssignJudgeView):
    def post(self, request, team_id, judge_id):
        team = Team.objects.get(id=self.kwargs['team_id'])
        team.assigned_judges.remove(judge_id)
        return redirect(f'/teams/{team.pk}/')


class AssignBoothView(LoginRequiredMixin, UserPassesTestMixin, View):
    def test_func(self):
        user = self.request.user
        team = Team.objects.get(id=self.kwargs['team_id'])
        return user.role == CustomUser.Roles.ADMIN or (
            user.role == CustomUser.Roles.COMPADMIN
            and team.competition_id.comp_Admin_id == user.pk
        )

    def post(self, request, team_id):
        team = Team.objects.get(id=self.kwargs['team_id'])
        form = AssignBoothForm(request.POST, instance=team)
        if form.is_valid():
            team.booth_number = form.cleaned_data['booth_number']
            team.save(update_fields=['booth_number'])
        return redirect(f'/teams/{team.pk}/')
    
class CompetitionTeamsView(LoginRequiredMixin, ListView):
    model = Team
    template_name = 'teams/team_list.html'
    context_object_name = 'teams'

    def get_queryset(self):
        return Team.objects.filter(
            competition_id=self.kwargs['competition_id']
        )
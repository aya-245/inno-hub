from django.contrib.auth import views as auth_views
from django.urls import path
from .views import views, users_views, awards_views, teams_views, criteria_views, evaluation_views, competitions_views, compAdmin_dashboard_views, judge_dashboard_views, participant_dashboard_views, admin_dashboard_views, homepage_views


urlpatterns = [
    path('', homepage_views.HomePageView.as_view(), name='home'),
    path('signup/', users_views.SignUpView.as_view()),
    path('dashboard/', views.dashboard),

    # competition routes
    path('competitions/', competitions_views.CompetitionListView.as_view()),
    path('competitions/create/', competitions_views.CompetitionCreateView.as_view()),
    path('competitions/<int:competition_id>/', competitions_views.CompetitionDetailView.as_view()),
    path('competitions/<int:competition_id>/edit/', competitions_views.CompetitionUpdateView.as_view()),
    path('competitions/<int:competition_id>/delete/', competitions_views.CompetitionDeleteView.as_view()),

    # award routes
    path('competitions/<int:competition_id>/awards/', awards_views.AwardListView.as_view()),
    path('competitions/<int:competition_id>/awards/create/', awards_views.AwardCreateView.as_view()),
    path('awards/<int:award_id>/edit/', awards_views.AwardUpdateView.as_view()),
    path('awards/<int:award_id>/delete/', awards_views.AwardDeleteView.as_view()),
    path('awards/<int:award_id>/assign-team/', awards_views.AssignWiningTeam.as_view()),

    # user routes
    #path('users/<int:user_id>/', users_views.UserDetails.as_view()),
    #path('users/<int:user_id>/update/', users_views.UpdateUserView.as_view()),
    #path('users/<int:user_id>/delete/', users_views.DeleteUserView.as_view()),


    # team routes
    path('teams/', teams_views.TeamListView.as_view()),
    path('competitions/<int:competition_id>/teams/create/', teams_views.CreateTeamView.as_view()),
    path('teams/<int:team_id>/', teams_views.TeamDetailsView.as_view()),
    path('teams/<int:team_id>/edit/', teams_views.UpdateTeamView.as_view()),
    path('teams/<int:team_id>/accept/', teams_views.AcceptTeam.as_view()),
    path('teams/<int:team_id>/reject/', teams_views.RejectTeam.as_view()),
    path('teams/<int:team_id>/delete/', teams_views.DeleteTeamView.as_view()),
    path('teams/<int:team_id>/members/add', teams_views.AddMemberView.as_view()),
    path('teams/<int:team_id>/members/<int:member_id>/remove/', teams_views.RemoveMemberView.as_view()),
    path('teams/<int:team_id>/booth/', teams_views.AssignBoothView.as_view()),
    path('teams/<int:team_id>/judges/add/', teams_views.AssignJudgeView.as_view()),
    path('teams/<int:team_id>/judges/<int:judge_id>/remove/', teams_views.RemoveJudgeView.as_view()),
    path('competitions/<int:competition_id>/teams/', teams_views.CompetitionTeamsView.as_view()),

    # evaluation routes
    path('evaluations/', evaluation_views.EvaluationListView.as_view()),
    path('competitions/<int:competition_id>/evaluations/', evaluation_views.CompetitionEvaluationListView.as_view()),
    path('teams/<int:team_id>/evaluations/create/', evaluation_views.EvaluationCreateView.as_view()),
    path('teams/<int:team_id>/evaluations/', evaluation_views.TeamEvaluationListView.as_view()),
    path('evaluations/<int:evaluation_id>/', evaluation_views.EvaluationDetailView.as_view()),
    path('evaluations/<int:evaluation_id>/edit/', evaluation_views.EvaluationUpdateView.as_view()),
    path('evaluations/<int:evaluation_id>/delete/', evaluation_views.EvaluationDeleteView.as_view()),

    # critera routes
    path('competitions/<int:competition_id>/criteria/', criteria_views.CriteriaListView.as_view()),
    path('competitions/<int:competition_id>/criteria/create/', criteria_views.CriteriaCreateView.as_view()),
    path('criteria/<int:criteria_id>/', criteria_views.CriteriaDetailView.as_view()),
    path('criteria/<int:criteria_id>/edit/', criteria_views.CriteriaUpdateView.as_view()),
    path('criteria/<int:criteria_id>/delete/', criteria_views.CriteriaDeleteView.as_view()),

    # dashboards routes
    path('dashboard/compAdmin/', compAdmin_dashboard_views.CompetitionAdminDashboardView.as_view()),
    path('dashboard/compAdmin/approve-project/<int:team_id>/', compAdmin_dashboard_views.ApproveProjectView.as_view(),name='approve_project'),
    path('dashboard/judge/', judge_dashboard_views.JudgeDashboardView.as_view()),
    path('dashboard/participant/', participant_dashboard_views.ParticipantDashboardView.as_view()),
    path('dashboard/admin/', admin_dashboard_views.AdminDashboardView.as_view(), name='admin_dashboard'),
    path('dashboard/admin/approve-request/<int:user_id>/', admin_dashboard_views.ApproveRoleRequestView.as_view(), name='approve_role_request'),
]
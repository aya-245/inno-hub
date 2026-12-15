# from django.contrib.auth import views as auth_views
from django.urls import path
from .views import views, users_views, awards_views, competitions_views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', users_views.SignUpView.as_view()),
    path('dashboard/', views.dashboard),

    # competition routes
    path('competitions/', competitions_views.CompetitionListView.as_view()),
    path('competitions/create/', competitions_views.CompetitionCreateView.as_view()),
    path('competitions/<int:competition_id>/', competitions_views.CompetitionDetailView.as_view()),
    path('competitions/<int:competition_id>/edit/', competitions_views.CompetitionUpdateView.as_view()),
    path('competitions/<int:competition_id>/delete/', competitions_views.CompetitionDeleteView.as_view()),

    # award routes
    path('awards/', awards_views.AwardListView.as_view()),
    path('awards/create/', awards_views.AwardCreateView.as_view()),
    path('awards/<int:award_id>/update/', awards_views.AwardUpdateView.as_view()),
    path('awards/', awards_views.AwardDeleteView.as_view()),

    # user routes
    path('users/<int:user_id>/', users_views.UserDetails.as_view()),
    path('users/<int:user_id>/update/', users_views.UpdateUserView.as_view()),
    path('users/<int:user_id>/delete/', users_views.DeleteUserView.as_view()),


    # team routes





    # evaluation routes





    # critera routes





]

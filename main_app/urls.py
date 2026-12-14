from django.contrib.auth import views as auth_views
from django.urls import path
from .views import views, users_views, awards_views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', users_views.SignUpView.as_view()),
    path('dashboard/', views.dashboard),

    # competition routes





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
    path('evaluations/', evaluation_views.EvaluationListView.as_view()),
    path('evaluations/create/', evaluation_views.EvaluationCreateView.as_view()),
    path('evaluations/<int:evaluation_id>/', evaluation_views.EvaluationDetailView.as_view()),
    path('evaluations/<int:evaluation_id>/edit/', evaluation_views.EvaluationUpdateView.as_view()),
    path('evaluations/<int:evaluation_id>/delete/', evaluation_views.EvaluationDeleteView.as_view()),

    # critera routes
    path('criteria/', criteria_views.CriteriaListView.as_view()),
    path('criteria/create/', criteria_views.CriteriaCreateView.as_view()),
    path('criteria/<int:criteria_id>/', criteria_views.CriteriaDetailView.as_view()),
    path('criteria/<int:criteria_id>/edit/', criteria_views.CriteriaUpdateView.as_view()),
    path('criteria/<int:criteria_id>/delete/', criteria_views.CriteriaDeleteView.as_view()),
]

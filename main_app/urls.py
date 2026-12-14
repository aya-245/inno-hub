from django.contrib.auth import views as auth_views
from django.urls import path
from .views import views, criteria_views, evaluation_views

urlpatterns = [
path('', views.home, name='home'),
# path('signup/', users_views.SignUpView.as_view()),
path('dashboard/', views.dashboard),

# competition routes





# award routes





# user routes





# team routes





# evaluation routes
    path('evaluations/', evaluation_views.EvaluationListView.as_view()),
    path('evaluations/create/', evaluation_views.EvaluationCreateView.as_view()),
    path('evaluations/<int:evaluation_id>/', evaluation_views.EvaluationDetailView.as_view()),
    path('evaluations/<int:evaluation_id>/edit/', evaluation_views.EvaluationUpdateView.as_view()),
    path('evaluations/<int:evaluation_id>/delete/', evaluation_views.EvaluationDeleteView.as_view()),





# criteria routes
    path('criteria/', criteria_views.CriteriaListView.as_view()),
    path('criteria/create/', criteria_views.CriteriaCreateView.as_view()),
    path('criteria/<int:criteria_id>/', criteria_views.CriteriaDetailView.as_view()),
    path('criteria/<int:criteria_id>/edit/', criteria_views.CriteriaUpdateView.as_view()),
    path('criteria/<int:criteria_id>/delete/', criteria_views.CriteriaDeleteView.as_view()),

]
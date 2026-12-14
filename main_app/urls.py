# from django.contrib.auth import views as auth_views
from django.urls import path
from .views import awards_views, views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup),
    path('dashboard/', views.dashboard),

    # competition routes

    # award routes
    path('awards/', awards_views.AwardListView.as_view()),
    path('awards/create/', awards_views.AwardCreateView.as_view()),
    path('awards/<int:award_id>/update/', awards_views.AwardUpdateView.as_view()),
    path('awards/', awards_views.AwardDeleteView.as_view())

    # user routes

    # team routes

    # evaluation routes

    # critera routes
]

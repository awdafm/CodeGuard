from unicodedata import name
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from .views import QuizListView
urlpatterns = [
    path('', views.dashboard, name ='dash'),
    path('signin/', auth_views.LoginView.as_view(), name='signin'),
    path('signout/',auth_views.LogoutView.as_view(),name='signout'),

    #password change
    path('password_change/',auth_views.PasswordChangeView.as_view(), name='password_change'),
    path('password_change/done/',auth_views.PasswordChangeDoneView.as_view(),name='password_change_done'),

    # reset password
    path('password_reset/',auth_views.PasswordResetView.as_view(),name='password_reset'),
    path('password_reset/done/', auth_views.PasswordResetDoneView.as_view(),name='password_reset_done'),
    path('reset/<uidb64>/<token>/',auth_views.PasswordResetConfirmView.as_view(),name='password_reset_confirm'),
    path('reset/done',auth_views.PasswordResetCompleteView.as_view(),name='password_reset_complete'),

    # user registration
    path('register/', views.register, name='signup'),

    #analyser
     path('test/', views.predict_view, name='predict'),

    #game page
    path('home/', views.home_view,name='home') ,

    #bqck from test
    path("test/home/", views.home_view, name="back"),

    #to levels
    path('level/<str:level>/', views.level_view, name='level_view'),

    #fakelogin
    path('games/fakelogin/', views.fakelogin, name='fakelogin'),
    path('games/fix', views.fix_view,name='fix'),

    #quiz
    path('level3/', QuizListView.as_view(), name='mainquiz'),
    path('level/level3/<pk>/', views.quiz_view, name="quizview"),
    path('level/level3/<pk>/save/', views.save_quiz_view, name='save_quiz'),
    path('level/level3/<pk>/data/', views.quiz_data_view, name="quiz_data_view"),
    path('games/try/', views.run_custom_function, name='try'),

    #survey
    # path('level/level5/', views.survey, name='survey'),
    path('survey/', views.survey, name='survey'),
    

]

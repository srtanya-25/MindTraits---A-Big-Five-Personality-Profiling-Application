from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('questions', views.QuestionViewSet)
router.register('responses', views.ResponseViewSet)
router.register('results', views.ResultViewSet)

urlpatterns = [
    path("", views.home_view, name="home"),
    path("signup/", views.signup_view, name="signup"),
    path("login/", views.login_view, name="login"),
    path("about/", views.about_view, name="about"),
    path("bigfive/", views.bigfive_view, name="bigfive"),
    path("questionnaire/<int:page>/", views.questionnaire_view, name="questionnaire"),
    path("result/", views.result_view, name="result"),
    path("logout/", views.logout_view, name="logout"),
    path("api/", include(router.urls)),
]
from django.urls import path
from .views import SandboxExecutionView

urlpatterns = [
    path("sandbox/run/", SandboxExecutionView.as_view()),
]

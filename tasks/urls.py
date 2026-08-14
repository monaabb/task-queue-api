from django.urls import path
from .views import SendEmailView, TaskStatusView

urlpatterns = [
    path("send-email/", SendEmailView.as_view(), name="send-email"),
    path("status/<str:task_id>/", TaskStatusView.as_view(), name="task-status"),
]
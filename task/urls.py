from task.views import (
    index, TagListView, change_status, TaskCreateView, TaskUpdateView, TaskDeleteView, TagCreateView, TagUpdateView,
    TagDeleteView,

)

from django.urls import path, include




urlpatterns = [
    path("", index, name="index"),
    path("create/", TaskCreateView.as_view(), name="task_create"),
    path("<int:pk>/update/", TaskUpdateView.as_view(), name="task_update"),
    path("<int:pk>/delete/", TaskDeleteView.as_view(), name="task_delete"),
    path("tags/", TagListView.as_view(), name="tag_list"),
    path("tags/create/", TagCreateView.as_view(), name="tag_create"),
    path("tags/<int:pk>/", TagUpdateView.as_view(), name="tag_update"),
    path("tags/<int:pk>/delete/", TagDeleteView.as_view(), name="tag_delete"),
    path("<int:pk>/change_status", change_status, name="change_status"),

]

app_name = "task"
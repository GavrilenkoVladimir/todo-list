from task.views import (
    index, TagListView, change_status,

)

from django.urls import path, include




urlpatterns = [
    path("", index, name="index"),
    path("tag/", TagListView.as_view(), name="tag_list"),
    path("/<int:pk>/change_status", change_status, name="change_status"),

]

app_name = "task"
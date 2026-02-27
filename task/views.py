from django.shortcuts import render

from task.models import Task


def index(request):
    tasks = Task.objects.all().order_by("is_done", "-created_at")
    context = {"task_list": tasks}
    return render(request, "task/index.html", context=context)

from django.urls import path
from .views import (
    student_create,
    StudentListView,
    StudentDetailView
)
urlpatterns = [
    path(
        'add/',
        student_create,
        name='student_add'
    ),
    path(
        '',
        StudentListView.as_view(),
        name='student_list'
    ),
    path(
        '<int:pk>/',
        StudentDetailView.as_view(),
        name='student_detail'
    ),
]
from django.shortcuts import render
from .models import student
from .serializers import StudentSerializer
from rest_framework.generics import ListAPIView
from .mypaginations import MyCursorPagination



# Create your views here.
class StudentList(ListAPIView):
    queryset = student.objects.all()
    serializer_class = StudentSerializer
    pagination_class = MyCursorPagination



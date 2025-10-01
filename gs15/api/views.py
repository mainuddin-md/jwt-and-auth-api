from .models import Student
from .serializers import StudentSerializer
from rest_framework import viewsets
# from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

class StudentModelViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    # filter_backends = [DjangoFilterBackend]
    # filterset_fields = ['city'] 
    filter_backends = [SearchFilter]
    search_fields = ['city']
    # search_fields = ['^name']
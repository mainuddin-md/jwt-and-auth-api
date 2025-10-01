#GenericAPIView and Model Mixin

from .models import Student
from .serializers import StudentSerializer
from rest_framework.generics import GenericAPIView
from rest_framework.mixins import ListModelMixin, CreateModelMixin, RetrieveModelMixin, UpdateModelMixin, DestroyModelMixin

# List and Create - PK Not Required
class LCStudentAPI(GenericAPIView, ListModelMixin, CreateModelMixin):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    def get(self, requests, *args, **kwargs):
        return self.list(requests, *args, **kwargs)
    
    def post(self, requests, *args, **kwargs):
        return self.create(requests, *args, **kwargs)
    
    
# Retrive Update and Destroy - PK Required
class RUDStudentAPI(GenericAPIView, RetrieveModelMixin, UpdateModelMixin, DestroyModelMixin):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    def get(self, requests, *args, **kwargs):
        return self.retrieve(requests, *args, **kwargs)

    def put(self, requests, *args, **kwargs):
        return self.update(requests, *args, **kwargs)

    def delete(self, requests, *args, **kwargs):
        return self.destroy(requests, *args, **kwargs)
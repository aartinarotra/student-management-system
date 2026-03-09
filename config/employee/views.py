from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from rest_framework.authentication import SessionAuthentication
from rest_framework.permissions import IsAuthenticatedOrReadOnly,IsAuthenticated
from.models import Employee
from.serializers import employeeserializer
class Employeedata(ModelViewSet):
    queryset=Employee.objects.all()
    serializer_class=employeeserializer
    authentication_classes=[SessionAuthentication]
    permission_classes=[IsAuthenticated]


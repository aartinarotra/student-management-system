from django.urls import path,include
from.views import Employeedata
from rest_framework.routers import DefaultRouter
router=DefaultRouter()
router.register('employee',Employeedata,basename='list')
urlpatterns = router.urls

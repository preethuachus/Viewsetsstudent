from rest_framework . routers import DefaultRouter
from .views import StudentViewset
from django.urls import path,include





router =DefaultRouter()
router.register(r'Student',StudentViewset)


urlpatterns=[
    path('',include(router.urls)),
]
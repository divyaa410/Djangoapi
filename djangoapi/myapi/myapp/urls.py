from django.urls import path,include
from .views import StudentViewSet,UserViewSet,ProductViewSet
from rest_framework.routers import DefaultRouter
router=DefaultRouter()
router.register(f"student",StudentViewSet)
router.register(f"user",UserViewSet)
router.register(f"product",ProductViewSet)
urlpatterns=[path('',include(router.urls))]
#localhost"8000/myapp/student


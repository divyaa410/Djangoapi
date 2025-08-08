from .models import Student,User,Product
from .serializer import StudentSerializer,UserSerializer,ProductSerializer
from rest_framework import viewsets
#create your views here
#localhost:8000/myapp/students=> ALL CURD Operations
class StudentViewSet(viewsets.ModelViewSet):
    queryset=Student.objects.all()
    serializer_class=StudentSerializer
class UserViewSet(viewsets.ModelViewSet):
    queryset=User.objects.all()
    serializer_class=UserSerializer
class ProductViewSet(viewsets.ModelViewSet):
    queryset=Product.objects.all()
    serializer_class=ProductSerializer


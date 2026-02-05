from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.http import JsonResponse
# from rest_framework import viewsets
from .serializers import StudentSerializers,EmployeeSerializers
from students.models import Student
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view,authentication_classes,permission_classes
from rest_framework.views import APIView
from Employee.models import Employee
from django.http import Http404
from rest_framework import generics,mixins, viewsets
from blogs.models import Blog, Comment
from blogs.serializers import BlogSerializers
from blogs.serializers import CommentSerializers
from .pagination import CustomPagination
from Employee.filters import EmployeeFilter
from rest_framework.filters import SearchFilter,OrderingFilter
from rest_framework.authentication import SessionAuthentication, BasicAuthentication,TokenAuthentication
from rest_framework.permissions import IsAuthenticated,IsAdminUser,AllowAny,IsAuthenticatedOrReadOnly,DjangoModelPermissions,DjangoModelPermissionsOrAnonReadOnly
from .custompermission import MyPermission
from  rest_framework.authtoken.views import ObtainAuthToken
from api.auth import CustomAuthToken
from api.auth import CustomAuthentication
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView, TokenVerifyView   
from rest_framework.throttling import UserRateThrottle, AnonRateThrottle
from api.throttling import JackrateThrottle




@api_view(['GET','POST'])
@authentication_classes([BasicAuthentication])
@permission_classes([IsAuthenticated])
def studentsView(request):
     if request.method == 'GET':

         students = Student.objects.all()
         serializer = StudentSerializers(students, many=True)
         return Response(serializer.data,status=status.HTTP_200_OK)
     elif request.method == 'POST':
          serializer = StudentSerializers(data=request.data)
          if serializer.is_valid():
               serializer.save()
               return Response(serializer.data,status=status.HTTP_201_CREATED)
          print(serializer.errors)
          return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET','PUT','DELETE'])
@authentication_classes([BasicAuthentication])
@permission_classes([IsAuthenticated])
def studentsDetailView(request,pk):
    try:
        student = Student.objects.get(pk=pk)
    except Student.DoesNotExist:
         return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
         serializer = StudentSerializers(student)
         return Response(serializer.data,status=status.HTTP_200_OK)
    elif request.method == 'PUT':
         serializer = StudentSerializers(student,data=request.data)
         if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
         else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    

# class EmployeeAPIView(APIView):
#     def get(self,request):
#         employees =Employee.objects.all()
#         serializer = EmployeeSerializers(employees,many=True)
#         return Response(serializer.data,status=status.HTTP_200_OK)
    
#     def post(self,request):
#             serializer = EmployeeSerializers(data=request.data)
#             if serializer.is_valid():
#                serializer.save()
#                return Response(serializer.data,status=status.HTTP_201_CREATED)
#             return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
# class EmployeeDetailView(APIView):
#     def get_object(self,pk):
#         try:
#             return Employee.objects.get(pk=pk)
#         except Employee.DoesNotExist:
#             raise Http404

#     def get(self,request,pk):
#         employee = self.get_object(pk)
#         serializer = EmployeeSerializers(employee)
#         return Response(serializer.data,status=status.HTTP_200_OK)
    
#     def put(self,request,pk):
#         employee = self.get_object(pk)
#         serializer = EmployeeSerializers(employee,data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_200_OK)
#         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
#     def delete(self,request,pk):
#         employee = self.get_object(pk)
#         employee.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)

#  mixins
"""
class EmployeeAPIView(mixins.ListModelMixin,
                     mixins.CreateModelMixin,
                     generics.GenericAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializers

    def get(self,request):
        return self.list(request)
    
    def post(self,request):
        return self.create(request)

class EmployeeDetailView(mixins.RetrieveModelMixin,
                       mixins.UpdateModelMixin,
                       mixins.DestroyModelMixin,
                       generics.GenericAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializers

    def get(self,request,pk):
        return self.retrieve(request,pk)
    
    def put(self,request,pk):
        return self.update(request,pk)
    
    def delete(self,request,pk):
        return self.destroy(request,pk)
 """        
    
# class EmployeeAPIView(generics.ListCreateAPIView):   
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSerializers             
    
# class EmployeeDetailView(generics.RetrieveUpdateDestroyAPIView):
#      queryset = Employee.objects.all()
#      serializer_class = EmployeeSerializers
#      lookup_field = 'pk'


# class EmployeeViewSet(viewsets.ViewSet):
#     def list(self,request):   
#         queryset = Employee.objects.all()
#         serializer = EmployeeSerializers(queryset,many=True)
#         return Response(serializer.data,status=status.HTTP_200_OK)
#     def create(self,request):
#         serializer = EmployeeSerializers(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_201_CREATED)
#         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
#     def retrieve(self,request,pk=None):
#         employee = get_object_or_404(Employee,pk=pk)
#         serializer = EmployeeSerializers(employee)
#         return Response(serializer.data,status=status.HTTP_200_OK)
#     def update(self,request,pk=None):
#             employee = get_object_or_404(Employee,pk=pk)
#             serializer = EmployeeSerializers(employee,data=request.data)
#             if serializer.is_valid():
#                serializer.save()
#                return Response(serializer.data,status=status.HTTP_200_OK)
#             return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
#     def destroy(self,request,pk=None):
#          employee = get_object_or_404(Employee,pk=pk)
#          employee.delete()
#          return Response(status=status.HTTP_204_NO_CONTENT)                        


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializers    
    pagination_class = CustomPagination 
#   filterset_fields = ['designation']  
    filterset_class = EmployeeFilter
    # authentication_classes = [ BasicAuthentication]
    # authentication_classes = [ TokenAuthentication]
    # authentication_classes = [ CustomAuthentication]
    # # authentication_classes = [ SessionAuthentication]
    # authentication_classes = [ JWTAuthentication]
    authentication_classes = [ SessionAuthentication]
    # permission_classes = [ IsAuthenticated]
    # permission_classes = [IsAuthenticated]
    permission_classes = [IsAuthenticatedOrReadOnly]
    # throttle_classes = [UserRateThrottle, AnonRateThrottle]
    throttle_classes = [JackrateThrottle,AnonRateThrottle]

# class BlogViewSet(generics.ListCreateAPIView):
#     queryset = Blog.objects.all()
#     serializer_class = BlogSerializers

# class CommentViewSet(generics.ListCreateAPIView):
#     queryset = Comment.objects.all()
#     serializer_class = CommentSerializers

# class BlogDetailView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Blog.objects.all()
#     serializer_class = BlogSerializers
#     lookup_field = 'pk'


# class CommentDetailView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Comment.objects.all()
#     serializer_class = CommentSerializers
#     lookup_field = 'pk'

class BlogViewSet(viewsets.ModelViewSet):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializers
    filter_backends = [SearchFilter,OrderingFilter]
    search_fields = ['blog_title','blog_body','comments__comment_text']
    ordering_fields = ['id','blog_title']
    # authentication_classes = [ BasicAuthentication]
    # # authentication_classes = [ SessionAuthentication]
    # # permission_classes = [ IsAdminUser]
    # # permission_classes = [ AllowAny]
    # # permission_classes = [ IsAuthenticated]
    # # permission_classes = [ IsAuthenticatedOrReadOnly]
    # # permission_classes = [ DjangoModelPermissions]
    # # permission_classes = [ DjangoModelPermissionsOrAnonReadOnly]
    # permission_classes = [ MyPermission]


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializers
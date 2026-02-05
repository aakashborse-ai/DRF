from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter 
from rest_framework.authtoken.views import ObtainAuthToken
from api.auth import CustomAuthToken
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView, TokenVerifyView        

router = DefaultRouter()
router.register('employee', views.EmployeeViewSet, basename='employee') 
router.register('blogs', views.BlogViewSet, basename='blogs')
router.register('comments', views.CommentViewSet, basename='comments')  

urlpatterns = [
    path('student/', views.studentsView),
    path('student/<int:pk>/', views.studentsDetailView),
    path('auth/', include('rest_framework.urls',namespace='rest_framework')),
    # path('gettoken/', ObtainAuthToken.as_view(), name='get_token'),
    # path('gettoken/', CustomAuthToken.as_view(), name='get_token'), 
    
   
   
   
    # path('employee/', views.EmployeeAPIView.as_view()),
    # path('employee/<int:pk>/', views.EmployeeDetailView.as_view()),
    path('', include(router.urls)), 
    path('gettoken/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('token/verify/', TokenVerifyView.as_view(), name='token_verify'),

    # path('blogs/', views.BlogViewSet.as_view()),
    # path('comments/', views.CommentViewSet.as_view()),

    # path('blogs/<int:pk>/', views.BlogDetailView.as_view()),
    # path('comments/<int:pk>/', views.CommentDetailView.as_view()),
]

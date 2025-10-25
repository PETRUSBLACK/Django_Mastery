from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

from . import views 

urlpatterns = [
    # path('', views.ProductMixinView.as_view()),
    path('auth/', obtain_auth_token),
    path('', views.ProductListCreateAPIView.as_view()),
    path('<int:pk>/update/', views.ProductUpdateAPIView.as_view()),
    path('<int:pk>/delete/', views.ProductDeleteAPIView.as_view()),
    path('<int:pk>/', views.ProductDetailAPIView.as_view()),
    # path('<int:pk>/', views.product_alt_view), 
    path('list/', views.ProductListAPIView.as_view()), 
    # path('list/', views.product_alt_view),

    # product_alt_view
    path('', views.ProductMixinView.as_view())
]
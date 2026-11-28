from django.urls import path , include
from . import views
from rest_framework import routers

router = routers.DefaultRouter()
#


urlpatterns = [
    path('signup/', views.sign_up, name='signup'),
    path('login/', views.login, name='login'),
    path('index/', views.portfolio, name='portfolio'),
    path('API/', include(router.urls)),
]
from django.urls import path
from . import views
urlpatterns = [
    path('',views.home,name='home'),
    path('create_user',views.create_user,name='create_user'),
    path('delet_user/<int:user_id>/',views.delet_user,name='delet_user'),
    path('update_user/<int:user_id>/',views.update_user,name='update_user'),

]

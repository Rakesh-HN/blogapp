from django.urls import path
from .views import home,about,post_detail,user_posts, create_post,edit_post,delete_post,register_user,login_user,logout_user

app_name = 'blogapp'

urlpatterns = [
    path('', home),
    path('about/',about),
    path('post/<int:post_id>/',post_detail),
    path('user/<str:username>/',user_posts),
    path('create/',create_post),
    path("ed it/<int:post_id>/",edit_post),
    path('delete/<int:post_id>/',delete_post),
    path('register/',register_user),
    path('login/',login_user),
    path('logout/',login_user)
]
from django.urls import path
from .views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('login',loginpage,name='login'),
    path('register',register,name='register'),
    path('logout',logoutpage,name='logout'),
    path('profile',profilepage,name='profile'),
    path('proedit',profiledit,name='proedit'),
    path('home',view_bloglist,name='home'),
    path('about',about,name='about'),
    path('contact',contact,name='contact'),
    path('contact_messages',contact_messages,name='contact_messages'),

    path('addblog',add_bloglist,name='addblog'),
    path('blogdetail',blogdetails,name='blogdetail'),
    path('category/<int:bid>',view_blogdetails,name='category'),
    path('adddetail',add_detailpage,name='adddetail'),
    path('detailpage/<int:did>',detailpage,name='detailpage'),

    path('editblog/<int:eid>',editblog,name='editblog'),
    path('deleteblog/<int:did>',deleteblog,name='delblog'),

    path('editblogdet/<int:eid>',editblog_details,name='editblogdet'),
    path('deleteblogdet/<int:pk>',deleteblog_details,name='deleteblogdet'),

    path('editdetpage/<int:eid>',edit_detailpage,name='editdetpage'),
    path('deletedetpage/<int:did>',delete_detailpage,name='deletedetpage'),

    path('article',article,name='article')


]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

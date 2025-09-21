from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Profile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    bio = models.TextField()
    email = models.EmailField()
    phone_no = models.IntegerField(null=True)

    def __str__(self):
        return self.user.username
    
class BlogList(models.Model):
    blog_img = models.ImageField(upload_to='bloglist')
    blog_name = models.CharField(max_length=50)
    blog_desc = models.TextField()

    def __str__(self):
        return self.blog_name

class BlogDetails(models.Model):
    blogdetails_img = models.ImageField(upload_to='blogdetails')
    blogdetails_name = models.CharField(max_length=100)
    blogdetails_desc = models.TextField()
    blogli = models.ForeignKey(BlogList,on_delete=models.CASCADE)


    def __str__(self):
        return self.blogdetails_name

class DetailPage(models.Model):
    detail_img = models.ImageField(upload_to='detailpage')
    detail_img2 = models.ImageField(upload_to='detailpage',null=True)
    detail_name = models.CharField(max_length=100)
    detail_intro = models.TextField(null=True)
    detail_desc = models.TextField()
    category = models.ForeignKey(BlogDetails,on_delete=models.CASCADE)

    def __str__(self):
        return self.detail_name

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
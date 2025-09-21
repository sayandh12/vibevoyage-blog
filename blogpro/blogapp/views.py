from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from django.contrib.auth import authenticate,login,logout
from .forms import *
from .models import *
from django.conf import settings
from django.core.mail import send_mail
# Create your views here.

def loginpage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request,username=username,password=password)
        if user:
            login(request,user)
            print('user authenticated')
            return redirect(view_bloglist)
        else:
            print('no such user!')
    return render(request,'login.html')

def register(request):
    if request.method == 'POST':
        form= RegisterForm(request.POST)
        if form.is_valid():
            a = form.save()
            Profile.objects.create(user = a)
            send_mail(f'Welcome {a.username}','Hello Welcome to VibeVoyage', settings.EMAIL_HOST_USER, [a.email])
            return redirect(loginpage)
    else:
        form = RegisterForm()
    return render(request,'register.html',{'form':form})

def logoutpage(request):
    logout(request)
    return redirect(view_bloglist)

def profilepage(request):
    usr = request.user
    pro = Profile.objects.get(user = usr)
    return render(request,'profile.html',{'pro':pro})

def profiledit(request):
    pro = Profile.objects.get(user = request.user)

    if request.method == 'POST':
        form = ProfileForm(request.POST,instance=pro)
        if form.is_valid():
            form.save()
            return redirect(profilepage)
    else:
        form = ProfileForm(instance=pro)
    return render(request,'profile_edit.html',{'form':form})

def home(request):
    return render(request,'home.html')

def about(request):
    return render(request,'about.html')

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        ContactMessage.objects.create(name=name, email=email, message=message)
        return redirect(contact) 

    return render(request, 'contact.html')

def contact_messages(request):
    messages = ContactMessage.objects.all().order_by('-created_at')
    return render(request, 'contact_messages.html', {'messages': messages})


#add blog
def add_bloglist(request): 
    if request.method == 'POST':
        form = BlogListForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return render(request,'blog_success.html')
            # return HttpResponse('blog added')
    else:
        form = BlogListForm()
    return render(request,'bloglist.html',{'form':form})


# view blog
def view_bloglist(request):
    blog = BlogList.objects.all()
    return render(request,'home.html',{'blog':blog})


#edit blog
def editblog(request,eid):
    blog = BlogList.objects.get(id = eid)
    if request.method == 'POST':
        form = BlogListForm(request.POST,request.FILES,instance=blog)
        if form.is_valid():
            form.save()
            return redirect(view_bloglist)
    else:
        form = BlogListForm(instance=blog)
    return render(request,'editblog.html',{'form':form})


#delete blog
def deleteblog(request,did):
    blog = BlogList.objects.get(id = did)
    if request.method == 'POST':
        blog.delete()
        return redirect(view_bloglist)
    
    return render(request,'deleteblog.html',{'blog':blog})


#add blog details
def blogdetails(request):
    if request.method == 'POST':
        form = BlogDetailsForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return render(request,'blog_success.html')
            # return HttpResponse('success')
    else:
        form = BlogDetailsForm()
    return render(request,'blogdetails.html',{'form':form})


#view blog details
def view_blogdetails(request,bid):
    category = get_object_or_404(BlogList, id=bid)
    blogs = BlogDetails.objects.filter(blogli=category)
    return render(request, 'category.html', {
        'blogs': blogs,
        'category': category
    })


#edit blog details
def editblog_details(request,eid):
    blog = BlogDetails.objects.get(id = eid)
    if request.method == 'POST':
        form = BlogDetailsForm(request.POST,request.FILES,instance=blog)
        if form.is_valid():
            form.save()
            return redirect(view_bloglist)
    else:
        form = BlogDetailsForm(instance=blog)
    return render(request,'editblogdet.html',{'form':form})


#delete blog details
def deleteblog_details(request,pk):
    blog = get_object_or_404(BlogDetails,pk = pk)
    if request.method == 'POST':
        blog.delete()
        return redirect(view_bloglist)
    
    return render(request,'deleteblog.html',{'blog':blog})


#add detail page
def add_detailpage(request):
    if request.method == 'POST':
        form = DetailPageForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return render(request,'blog_success.html')
            # return HttpResponse('detailpage added')
    else:
        form = DetailPageForm()
    return render(request,'add_detailpage.html',{'form':form})


#view detail page
def detailpage(request,did):
    blog = get_object_or_404(DetailPage, category = did)
    return render(request,'detailpage.html',{'blog':blog})
    # blog = DetailPage.objects.get(category = did)
    # return render(request,'detailpage.html',{'blog':blog})

#edit detail page
def edit_detailpage(request,eid):
    blog = DetailPage.objects.get(id = eid)
    if request.method == 'POST':
        form = DetailPageForm(request.POST,request.FILES,instance=blog)
        if form.is_valid():
            form.save()
            return redirect(view_bloglist)
    else:
        form = DetailPageForm(instance=blog)
    return render(request,'edit_detailpage.html',{'form':form})

#delete detail page
def delete_detailpage(request,pk):
    blog = get_object_or_404(DetailPage,pk = pk)
    if request.method == 'POST':
        blog.delete()
        return redirect(view_bloglist)
    
    return render(request,'deleteblog.html',{'blog':blog})

#article page
def article(request):
    return render(request,'article.html')


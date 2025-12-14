from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render,redirect
from shop.models import Category,Product
from django.views import View
from shop.forms import  Signupform,Loginform,Categoryform,Productform,Stockform
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse

@method_decorator(login_required,name='dispatch')
class CategoryView(View):
    def get(self,request):
        c=Category.objects.all()
        context={'cat':c}
        return render(request,'category.html',context)


@method_decorator(login_required,name='dispatch')
class ProductView(View):
    def get(self, request,i):
        c=Category.objects.get(id=i)
        context = {'category': c}
        return render(request, "products.html",context)

@method_decorator(login_required,name='dispatch')
class ProductDetail(View):
    def get(self, request,i):
        c=Product.objects.get(id=i)
        context = {'product':c}
        return render(request, "productdetails.html",context)

class Register(View):
    def get(self,request):
        form_instance=Signupform()
        context={'form':form_instance}
        return render(request,'register.html', context)

    def post(self,request):
        form_instance = Signupform(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('shop:login')

class UserLogin(View):
    def get(self,request):
        form_instance=Loginform()
        context={'form':form_instance}
        return render(request,'login.html',context)

    def post(self,request):
        form_instance = Loginform(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data
            u=data['username']
            p=data['password']
            user=authenticate(username=u,password=p)

            if user:
                login(request,user)
                return redirect('category')
            else:
                messages.error(request, "invalid user credentials")
                return redirect('shop:login')

class UserLogout(View):
    def get(self,request):
      logout(request)
      return redirect('shop:login')

def admin_required(fun):
    def wrapper(request):
        if not request.user.is_superuser:
            return HttpResponse("not allowed")
        else:
            return fun(request)
    return wrapper

@method_decorator(admin_required,name="dispatch")
@method_decorator(login_required,name='dispatch')
class Addcategory(View):
    def get(self,request):
        form_instance=Categoryform()
        context={'form':form_instance}
        return render(request,'addcategory.html', context)

    def post(self,request):
        form_instance = Categoryform(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('shop:category')
@method_decorator(login_required,name='dispatch')
class Addproduct(View):
    def get(self,request):
        form_instance=Productform()
        context={'form':form_instance}
        return render(request,'addproduct.html', context)

    def post(self,request):
        form_instance = Productform(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('shop:category')

class StockEdit(View):
    def get(self,request,i):
        b = Product.objects.get(id=i)
        form_instance = Stockform(instance=b)
        context = {'form': form_instance}
        return render(request, 'stockedit.html',context)

    def post(self,request,i):

        b = Product.objects.get(id=i)
        form_instance = Stockform(request.POST,instance=b)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('shop:category')
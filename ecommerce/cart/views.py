from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render,redirect

from django.views import View

from shop.models import Product

from cart.models import Cart,Order,Order_items

from cart.forms import Orderform
import uuid
import razorpay

from django.views.decorators.csrf import  csrf_exempt
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required


# Create your views here.

@method_decorator(login_required,name='dispatch')
class Addcart(View):
    def get(self,request,i):
        p=Product.objects.get(id=i)
        u=request.user
        try:
            c=Cart.objects.get(user=u,product=p)#checks whether that product is already added to cart table
            c.quantity+=1 #incerements quantity by 1
            c.save()
        except:
            c=Cart.objects.create(user=u,product=p,quantity=1)
            c.save()

        return redirect('cart:cart')


@method_decorator(login_required,name='dispatch')
class CartView(View):
    def get(self, request):
        u = request.user
        c = Cart.objects.filter(user=u)
        total = 0
        for i in c:
            total = total + i.subtotal()
        context = {'cart': c, 'total': total}

        return render(request, 'cart.html', context)

class Cartdecrement(View):
    def get(self,request,i):
        try:
            c=Cart.objects.get(id=i)
            if(c.quantity>1):
             c.quantity-=1
             c.save()
            else:
                c.delete()
        except:
             pass
        return redirect('cart:cart')


class Remove(View):
    def get(self, request, i):
        u = request.user
        p = Product.objects.get(id=i)
        c = Cart.objects.get(user=u, product=p)
        c.delete()

        return redirect('cart:cart')




class Checkout(View):
    def get(self,request):
        form_instance=Orderform()
        context={'form':form_instance}
        return render(request,'checkout.html',context)

    def post(self,request):
        form_instance=Orderform(request.POST)
        if form_instance.is_valid():
           o= form_instance.save(commit=False)
           u=request.user
           o.user=u
           c=Cart.objects.filter(user=u)
           total=0
           for i in c:
                total+=i.subtotal()
                print(total)
                o.amount=total
                o.save()
                if(o.payment_method=="ONLINE"):
                    client=razorpay.Client(auth=('rzp_test_RnRKy05OxZA7vQ','ml5jvuFULFhHicBPy5QmRiZ8'))
                    response_payment=client.order.create({'amount':(o.amount)*100,'currency':'INR'})
                    print(response_payment)
                    id=response_payment['id']

                    o.order_id=id
                    o.save()
                    context = {'payment': response_payment}
                else:#COD
                    id='order_COD'+uuid.uuid4().hex[:14]
                    o.order_id=id
                    o.is_ordered=True
                    o.save()
                    for i in c:
                        item = Order_items.objects.create(order=o, product=i.product, quantity=i.quantity)
                        item.save()
                        item.product.stock -= i.quantity
                        item.product.save()
                        # delete the cart
                        c.delete()



        return render(request,'payment.html')
#csrf_exempt  to ignore csrf verification
# @csrf_exempt
# def f():
#     pass


#CSRF_EXEMPT -to ignore csrf verification for this view
@method_decorator(csrf_exempt,name='dispatch')
class Payment_success(View):
    def post(self,request):
        print(request.user.username)
        response=request.POST
        # print(response)
        id=response['razorpay_order_id']
        o=Order.objects.get(order_id=id) #reads the order id from the razorpay response
        o.is_ordered=True #
        o.save()


        u=request.user
        c=Cart.objects.filter(user=u)
        for i in c:
            item=Order_items.objects.create(order=o,product=i.product,quantity=i.quantity)
            item.save()
            item.product.stock-=i.quantity
            item.product.save()
            #delete the cart
            c.delete()

        return render(request,'payment_success.html')

class Your_order(View):
    def get(self,request):
        u=request.user
        o=Order.objects.filter(user=u,is_ordered=True)
        context={'orders':o}
        return render(request,'your_order.html',context)
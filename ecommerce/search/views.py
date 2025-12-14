from django.shortcuts import render
from django.views import View
from shop.models import Product
from django.db.models import Q
class SearchView(View):
    def get(self,request):
        query=request.GET["q"] #reads the keyword
        print(query)

        #ORM query to filter records from tables(two or more records)
        p=Product.objects.filter(Q(name__icontains=query)|Q(price__icontains=query)|Q(stock__icontains=query)) #case_insensitive
        print(p)
        context={'products':p, 'query':query}
        return render(request,'search.html',context)
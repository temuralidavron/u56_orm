from django.shortcuts import render
from .models import Product
# Create your views here.

def product_list(request):
    products=Product.objects.all()   # select * from product
    product_count=Product.objects.count()  # select count(*) from product
    ord=Product.objects.order_by('-name')    # select * from product order by name desc
    bir=Product.objects.first()      # select * from product order by limit 1
    uxiri=Product.objects.last()
    data=Product.objects.filter(price=4500)
    filter_pr=Product.objects.filter(price__gte=30034543,quantity__lte=2).order_by('price')


    context={
        'products':filter_pr,
        'count':product_count,
        'bir':bir,
        'uxiri':uxiri,
        'data':data
    }
    return render(request,'product/product_list.html',context)
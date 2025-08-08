from django.shortcuts import render
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Product

def product_list(request):
    products_list = Product.objects.all()

    # 1. Search by name or brand
    query = request.GET.get('q')
    if query:
        products_list = products_list.filter(Q(name__icontains=query) | Q(brand__icontains=query))

    # 2. Filter by price range
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    if min_price:
        products_list = products_list.filter(price__gte=min_price)
    if max_price:
        products_list = products_list.filter(price__lte=max_price)

    # 3. Filter by availability
    availability = request.GET.get('is_available')
    if availability:
        products_list = products_list.filter(is_available=True)
    
    total_results = products_list.count()

    # 4. Paginate 10 products per page
    paginator = Paginator(products_list, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'query': query or '',
        'min_price': min_price,
        'max_price': max_price,
        'availability': availability,
        'total_results': total_results,
    }
    
    return render(request, 'store/product_list.html', context)
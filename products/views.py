from django.shortcuts import render


def product_list(request):
    """Display the pharmaceutical products module overview."""
    return render(request, 'products/list.html')

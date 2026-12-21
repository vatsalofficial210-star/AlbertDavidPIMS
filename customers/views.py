from django.shortcuts import render


def customer_portal(request):
    """Display the customer portal overview."""
    return render(request, 'customers/index.html')

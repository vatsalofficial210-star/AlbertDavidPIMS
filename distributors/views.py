from django.shortcuts import render


def distributor_portal(request):
    """Display the distributor network portal overview."""
    return render(request, 'distributors/index.html')

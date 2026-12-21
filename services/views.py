from django.shortcuts import render


def service_list(request):
    """Display the pharmaceutical services module overview."""
    return render(request, 'services/list.html')

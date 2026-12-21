from django.shortcuts import render


def home(request):
    """Render the AlbertDavidPIMS landing page."""
    modules = [
        {
            'title': 'Pharmaceutical Products',
            'description': 'Browse formulations, dosage forms, and product specifications.',
            'url_name': 'products:list',
        },
        {
            'title': 'Services',
            'description': 'Explore manufacturing, quality assurance, and regulatory services.',
            'url_name': 'services:list',
        },
        {
            'title': 'Enquiries',
            'description': 'Submit product, partnership, or medical information enquiries.',
            'url_name': 'enquiries:create',
        },
        {
            'title': 'Distributors',
            'description': 'Manage regional distribution partners and supply channels.',
            'url_name': 'distributors:index',
        },
        {
            'title': 'Customers',
            'description': 'Access customer accounts, orders, and support resources.',
            'url_name': 'customers:index',
        },
        {
            'title': 'Administration',
            'description': 'Internal staff dashboard for platform oversight and records.',
            'url_name': 'administration:dashboard',
        },
    ]
    return render(request, 'core/home.html', {'modules': modules})


def about(request):
    """Render the platform overview and project abstract page."""
    return render(request, 'core/about.html')

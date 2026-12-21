from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import render

from enquiries.models import Enquiry


@login_required
def dashboard(request):
    """Render the staff-only administration dashboard."""
    if not request.user.is_staff:
        raise PermissionDenied('Staff access is required to view the administration dashboard.')

    recent_enquiries = Enquiry.objects.all()[:5]
    context = {
        'enquiry_count': Enquiry.objects.count(),
        'recent_enquiries': recent_enquiries,
    }
    return render(request, 'administration/dashboard.html', context)

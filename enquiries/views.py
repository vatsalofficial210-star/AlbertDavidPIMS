from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import EnquiryForm


def enquiry_create(request):
    """Display and process the enquiry submission form."""
    if request.method == 'POST':
        form = EnquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Thank you. Your enquiry has been recorded and will be reviewed shortly.',
            )
            return redirect('enquiries:create')
        messages.error(request, 'Please correct the highlighted errors below.')
    else:
        form = EnquiryForm()

    return render(request, 'enquiries/create.html', {'form': form})

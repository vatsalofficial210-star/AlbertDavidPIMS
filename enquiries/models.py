from django.db import models


class Enquiry(models.Model):
    """Stores customer, distributor, or general platform enquiries."""

    class Status(models.TextChoices):
        NEW = 'new', 'New'
        IN_REVIEW = 'in_review', 'In Review'
        RESOLVED = 'resolved', 'Resolved'

    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    organization = models.CharField(max_length=150, blank=True)
    subject = models.CharField(max_length=180)
    message = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.NEW,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Enquiries'

    def __str__(self) -> str:
        return f'{self.subject} ({self.full_name})'

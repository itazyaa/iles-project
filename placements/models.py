from django.db import models
from django.core.exceptions import ValidationError
from django.conf import settings

class InternshipPlacement(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        limit_choices_to={'role': 'student'},
        related_name='placements'
    )
    workplace_supervisor = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.SET_NULL, 
        null=True, 
        related_name='supervised_placements'
    )
    academic_supervisor = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.SET_NULL, 
        null=True, 
        related_name='academic_placements'
    )
    
    company_name = models.CharField(max_length=200)
    company_address = models.TextField()
    company_contact = models.CharField(max_length=100, blank=True)
    
    start_date = models.DateField()
    end_date = models.DateField()
    
    STATUS_CHOICES = (
        ('pending', 'Pending Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('completed', 'Completed'),
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def clean(self):
        if self.start_date > self.end_date:
            raise ValidationError("Start date must be before end date")
        
        # Prevent overlapping placements
        overlapping = InternshipPlacement.objects.filter(
            student=self.student,
            start_date__lte=self.end_date,
            end_date__gte=self.start_date
        ).exclude(pk=self.pk)
        
        if overlapping.exists():
            raise ValidationError("Student already has an overlapping internship placement")
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.student.username} - {self.company_name} ({self.status})"
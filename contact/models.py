from django.db import models
from django.core.exceptions import ValidationError

# Create your models here.
class Contact(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()
    message=models.TextField()

    def clean(self):
        if Contact.objects.filter(email__iexact=self.email).exclude(pk=self.pk).exists():
            raise ValidationError({"email": "This email is already registered."})

    def __str__ (self):
        return self.name
    
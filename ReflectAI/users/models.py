from django.db import models
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _
from django.conf import settings
from django.utils import timezone
user=settings.AUTH_USER_MODEL

def now():
    return timezone.now()

class UserConsent(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,related_name="profile")
    email=models.EmailField(_('email address'),unique=True) # enables lazy translation for text string
   # user_id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    consent_version=models.CharField(max_length=10)
    accepted_at=models.DateTimeField(auto_now_add=True)
    emergency_contact=models.CharField(max_length=10,blank=False)

    def __str__(self):
        return (f"{self.user.username} profile")


 
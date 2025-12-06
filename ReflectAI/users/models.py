from django.db import models
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _
import uuid

class UserConsent(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,blank=False,unique=False)
    email=models.EmailField(_('email address'),unique=True) # enables lazy translation for text string
   # user_id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    consent_version=models.CharField(max_length=10)
    accepted_at=models.DateTimeField(auto_now_add=True)
    emergency_contact=models.CharField(max_length=10,blank=False)


 
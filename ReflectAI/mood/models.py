from django.db import models
from django.contrib.auth.models import User

class moodEntry(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    mood_label=models.CharField(max_length=50)
    created_at=models.DateTimeField(auto_now_add=True)
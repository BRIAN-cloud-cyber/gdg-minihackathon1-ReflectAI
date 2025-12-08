from django.db import models
from django.contrib.auth.models import User
import uuid

class Conversation(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name="conversations")
    created_at=models.DateTimeField(auto_now_add=True)
    mood_score=models.FloatField(null=True)
    title=models.CharField(max_length=255,blank=True)
    summary=models.TextField(blank=True) # auto-generated summary

    def __str__(self):
        return (f"Conversation {self.id} ({self.user})")

class Message(models.Model):
    ROLE_CHOICES=[
        ("user", "User"),
        ("assistant","Assistant"),
        ("system","System"),
    ]
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    Conversation=models.ForeignKey(User,on_delete=models.CASCADE,related_name="messages")
    role=models.CharField(max_length=20,choices=ROLE_CHOICES)
    text=models.TextField()
    metadata=models.JSONField(default=dict,blank=True) #entities
    created_at=models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering=["created_at"]
    def __str__(self):
        return f"{self.role}: {self.text[:60]}"

 

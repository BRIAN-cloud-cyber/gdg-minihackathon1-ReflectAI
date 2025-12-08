from django.db import models
from django.contrib.auth.models import User

class ConsentRecord(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name="consents")
    version=models.CharField(max_length=10)
    accepted_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return(f"consent{self.version} for {self.user}")


 
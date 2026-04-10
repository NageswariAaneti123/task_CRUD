from django.db import models

# Create your models here.
class Task(models.Model):
    id=models.IntegerField(primary_key=True)
    title=models.CharField(max_length=100)
    completed=models.BooleanField(default=False)
    created_at=models.DateField(auto_now_add=True)
    
    def __str__(self):
        return self.title
    

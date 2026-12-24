from django.db import models

# Create your models here.
class Todo(models.Model):
    task=models.CharField(max_length=50)
    is_completed=models.BooleanField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return self.task
        
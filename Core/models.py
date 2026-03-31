from django.db import models

class Note(models.Model):
 title = models.CharField(max_length=225)
 content = models.TextField()

 def __str__(self):
     self.title


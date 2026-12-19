from django.db import models

# class Profile()


class Category(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name
    
    
class Events(models.Model):
    title = models.CharField(max_length=200)
    desc = models.TextField()
    category = models.ForeignKey(Category,on_delete=models.CASCADE)
    lokation = models.CharField(max_length=240)
    billet = models.IntegerField()
    count_billet = models.IntegerField()
    status = models.BooleanField(default=False)
    
    def __str__(self):
        return self.title

class Request(models.Model):
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    event = models.ForeignKey(Events, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Request by {self.user.username} for {self.event.title}"
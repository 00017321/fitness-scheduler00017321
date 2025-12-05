
from django.db import models
from django.contrib.auth import get_user_model
User = get_user_model()

class Trainer(models.Model):
    name = models.CharField(max_length=120)
    bio = models.TextField(blank=True)
    active = models.BooleanField(default=True)
    def __str__(self): return self.name

class ClassSession(models.Model):
    title = models.CharField(max_length=150)
    trainer = models.ForeignKey(Trainer, on_delete=models.SET_NULL, null=True, blank=True, related_name='sessions')
    schedule = models.DateTimeField()
    capacity = models.PositiveIntegerField(default=15)
    description = models.TextField(blank=True)
    is_canceled = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.title} - {self.schedule:%Y-%m-%d %H:%M}"

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    session = models.ForeignKey(ClassSession, on_delete=models.CASCADE, related_name='bookings')
    status = models.CharField(max_length=20, default='active')
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        unique_together = ('user','session')
    def __str__(self): return f"{self.user} -> {self.session}"

class Goal(models.Model):
    GOAL_STATUS = [('in_progress','In progress'),('completed','Completed')]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='goals')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    target_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=GOAL_STATUS, default='in_progress')
    progress_pct = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.title} ({self.user})"

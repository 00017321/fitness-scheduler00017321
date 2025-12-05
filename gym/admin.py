
from django.contrib import admin
from .models import Trainer, ClassSession, Booking, Goal

@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):
    list_display = ('name','active')

@admin.register(ClassSession)
class ClassSessionAdmin(admin.ModelAdmin):
    list_display = ('title','trainer','schedule','capacity','is_canceled')
    list_filter = ('is_canceled','trainer')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('user','session','status','created_at')

@admin.register(Goal)
class GoalAdmin(admin.ModelAdmin):
    list_display = ('title','user','status','progress_pct','target_date')

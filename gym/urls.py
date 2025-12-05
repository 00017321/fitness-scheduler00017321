
from django.urls import path
from .views import (custom_login, SignUpView, ClassListView, ClassDetailView, BookSessionView,
                    MyBookingsView, ProfileView, DashboardView, AddTrainerView, AddSessionView,
                    GoalCreateView, GoalUpdateView)

app_name = 'gym'

urlpatterns = [
    path('', ClassListView.as_view(), name='class_list'),
    path('classes/', ClassListView.as_view(), name='classes'),
    path('session/<int:pk>/', ClassDetailView.as_view(), name='class_detail'),
    path('session/<int:pk>/book/', BookSessionView.as_view(), name='class_book'),
    path('my-bookings/', MyBookingsView.as_view(), name='my_bookings'),
    path('profile/', ProfileView.as_view(), name='profile'),

    path('accounts/login/', custom_login, name='login'),
    path('accounts/signup/', SignUpView.as_view(), name='signup'),

    path('dashboard/', DashboardView.as_view(), name='dashboard'),
    path('dashboard/add-trainer/', AddTrainerView.as_view(), name='add_trainer'),
    path('dashboard/add-session/', AddSessionView.as_view(), name='add_session'),

    path('goals/add/', GoalCreateView.as_view(), name='goal_add'),
    path('goals/<int:pk>/edit/', GoalUpdateView.as_view(), name='goal_edit'),
]

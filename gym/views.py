
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, TemplateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth import login
from django.contrib import messages
from django.urls import reverse_lazy
from .forms import SignUpForm, LoginForm, TrainerForm, SessionForm, GoalForm
from .models import ClassSession, Trainer, Booking, Goal
from .services import try_book_session

def custom_login(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if user.is_staff:
                return redirect('gym:dashboard')
            return redirect('gym:class_list')
    else:
        form = LoginForm()
    return render(request, 'registration/login.html', {'form': form})

class SignUpView(CreateView):
    form_class = SignUpForm
    template_name = 'registration/signup.html'
    success_url = reverse_lazy('login')
    def form_valid(self, form):
        role = form.cleaned_data.get('role')
        user = form.save(commit=False)
        if role == 'admin':
            user.is_staff = True
        user.save()
        return super().form_valid(form)

class ClassListView(ListView):
    model = ClassSession
    template_name = 'gym/class_list.html'

class ClassDetailView(DetailView):
    model = ClassSession
    template_name = 'gym/class_detail.html'

class BookSessionView(LoginRequiredMixin, View):
    def post(self, request, pk):
        session = get_object_or_404(ClassSession, pk=pk)
        if request.user.is_staff:
            messages.error(request, 'Admins cannot book classes.')
            return redirect('gym:class_detail', pk=pk)
        res = try_book_session(request.user, session)
        if res is None:
            messages.error(request, 'Could not book (full or already booked).')
        else:
            messages.success(request, 'Booked successfully.')
        return redirect('gym:class_detail', pk=pk)

class MyBookingsView(LoginRequiredMixin, ListView):
    model = Booking
    template_name = 'gym/my_bookings.html'
    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user).select_related('session')

class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = 'gym/profile.html'

class GoalCreateView(LoginRequiredMixin, CreateView):
    model = Goal
    form_class = GoalForm
    template_name = 'gym/goal_form.html'
    success_url = reverse_lazy('gym:profile')
    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class GoalUpdateView(LoginRequiredMixin, UpdateView):
    model = Goal
    form_class = GoalForm
    template_name = 'gym/goal_form.html'
    success_url = reverse_lazy('gym:profile')
    def get_queryset(self):
        return Goal.objects.filter(user=self.request.user)

class StaffRequiredMixin(UserPassesTestMixin):
    def test_func(self): return self.request.user.is_staff

class DashboardView(LoginRequiredMixin, StaffRequiredMixin, TemplateView):
    template_name = 'gym/dashboard.html'
    def get(self, request, *args, **kwargs):
        trainers = Trainer.objects.all()
        sessions = ClassSession.objects.order_by('-schedule')
        return render(request, self.template_name, {'trainers': trainers, 'sessions': sessions})

class AddTrainerView(LoginRequiredMixin, StaffRequiredMixin, CreateView):
    model = Trainer
    form_class = TrainerForm
    template_name = 'gym/add_trainer.html'
    success_url = reverse_lazy('gym:dashboard')

class AddSessionView(LoginRequiredMixin, StaffRequiredMixin, CreateView):
    model = ClassSession
    form_class = SessionForm
    template_name = 'gym/add_session.html'
    success_url = reverse_lazy('gym:dashboard')

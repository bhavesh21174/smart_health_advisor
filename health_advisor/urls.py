from django.urls import path
from . import views

app_name = 'health_advisor'

urlpatterns = [
    path('', views.home, name='home'),
    path('quick-actions/', views.quick_actions, name='quick_actions'),
    path('disease/<int:disease_id>/', views.disease_advice, name='disease_advice'),
    path('symptom-checker/', views.symptom_checker, name='symptom_checker'),
    
    # Authentication URLs
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # User Dashboard and Profile
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('health-prediction/', views.health_prediction, name='health_prediction'),
    
    # New Features
    path('bmi-calculator/', views.bmi_calculator, name='bmi_calculator'),
    path('calorie-tracker/', views.calorie_tracker, name='calorie_tracker'),
    path('meal-planner/', views.meal_planner, name='meal_planner'),
    path('water-intake/', views.water_intake, name='water_intake'),
    path('exercise-tracker/', views.exercise_tracker, name='exercise_tracker'),
    path('health-tips/', views.health_tips, name='health_tips'),
]

from django.contrib import admin
from .models import (
    Disease, FoodRecommendation, UserProfile, HealthPrediction,
    BMICalculator, CalorieTracker, MealPlanner, WaterIntake, 
    ExerciseTracker, HealthTip
)


@admin.register(Disease)
class DiseaseAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at', 'updated_at']
    search_fields = ['name']
    ordering = ['name']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(FoodRecommendation)
class FoodRecommendationAdmin(admin.ModelAdmin):
    list_display = ['food_name', 'food_type', 'disease', 'created_at', 'updated_at']
    list_filter = ['food_type', 'disease']
    search_fields = ['food_name', 'disease__name']
    ordering = ['disease', 'food_type', 'food_name']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'age', 'gender', 'bmi', 'bmi_category', 'activity_level', 'created_at']
    list_filter = ['gender', 'activity_level', 'created_at']
    search_fields = ['user__username', 'user__email']
    ordering = ['-created_at']
    readonly_fields = ['bmi', 'bmi_category', 'bmr', 'daily_calories', 'created_at', 'updated_at']
    
    fieldsets = (
        ('User Information', {
            'fields': ('user', 'age', 'gender', 'height', 'weight')
        }),
        ('Lifestyle', {
            'fields': ('activity_level', 'medical_conditions')
        }),
        ('Calculated Metrics', {
            'fields': ('bmi', 'bmi_category', 'bmr', 'daily_calories'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(HealthPrediction)
class HealthPredictionAdmin(admin.ModelAdmin):
    list_display = ['user', 'disease', 'risk_level', 'risk_score', 'created_at']
    list_filter = ['risk_level', 'disease', 'created_at']
    search_fields = ['user__username', 'disease__name']
    ordering = ['-created_at']
    readonly_fields = ['created_at']


@admin.register(BMICalculator)
class BMICalculatorAdmin(admin.ModelAdmin):
    list_display = ['user', 'bmi', 'category', 'created_at']
    list_filter = ['category', 'created_at']
    search_fields = ['user__username']
    ordering = ['-created_at']
    readonly_fields = ['created_at']


@admin.register(CalorieTracker)
class CalorieTrackerAdmin(admin.ModelAdmin):
    list_display = ['user', 'date', 'total_calories', 'target_calories', 'created_at']
    list_filter = ['date', 'created_at']
    search_fields = ['user__username']
    ordering = ['-date']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(MealPlanner)
class MealPlannerAdmin(admin.ModelAdmin):
    list_display = ['user', 'date', 'meal_type', 'calories', 'created_at']
    list_filter = ['meal_type', 'date', 'created_at']
    search_fields = ['user__username', 'food_items']
    ordering = ['date', 'meal_type']
    readonly_fields = ['created_at']


@admin.register(WaterIntake)
class WaterIntakeAdmin(admin.ModelAdmin):
    list_display = ['user', 'date', 'time', 'amount_ml', 'created_at']
    list_filter = ['date', 'created_at']
    search_fields = ['user__username']
    ordering = ['-date', '-time']
    readonly_fields = ['created_at']


@admin.register(ExerciseTracker)
class ExerciseTrackerAdmin(admin.ModelAdmin):
    list_display = ['user', 'date', 'exercise_name', 'exercise_type', 'duration_minutes', 'calories_burned']
    list_filter = ['exercise_type', 'date', 'created_at']
    search_fields = ['user__username', 'exercise_name']
    ordering = ['-date', '-created_at']
    readonly_fields = ['created_at']


@admin.register(HealthTip)
class HealthTipAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'is_featured', 'created_at']
    list_filter = ['category', 'is_featured', 'created_at']
    search_fields = ['title', 'content']
    ordering = ['-is_featured', '-created_at']
    readonly_fields = ['created_at', 'updated_at']
    list_editable = ['is_featured']

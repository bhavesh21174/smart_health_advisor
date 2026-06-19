from django.db import models
from django.contrib.auth.models import User


class Disease(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    health_tips = models.TextField(help_text="Basic health tips for this disease")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class FoodRecommendation(models.Model):
    FOOD_TYPE_CHOICES = [
        ('recommended', 'Recommended'),
        ('avoid', 'Avoid'),
    ]

    food_name = models.CharField(max_length=100)
    food_type = models.CharField(max_length=20, choices=FOOD_TYPE_CHOICES)
    disease = models.ForeignKey(Disease, on_delete=models.CASCADE, related_name='food_recommendations')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.food_name} ({self.get_food_type_display()}) for {self.disease.name}"

    class Meta:
        ordering = ['food_type', 'food_name']
        unique_together = ['food_name', 'disease']


class UserProfile(models.Model):
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
    ]
    
    ACTIVITY_LEVEL_CHOICES = [
        ('sedentary', 'Sedentary (little or no exercise)'),
        ('light', 'Light (exercise 1-3 days/week)'),
        ('moderate', 'Moderate (exercise 3-5 days/week)'),
        ('active', 'Active (exercise 6-7 days/week)'),
        ('very_active', 'Very Active (physical job or exercise twice a day)'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    height = models.FloatField(help_text="Height in cm")
    weight = models.FloatField(help_text="Weight in kg")
    activity_level = models.CharField(max_length=20, choices=ACTIVITY_LEVEL_CHOICES)
    medical_conditions = models.ManyToManyField(Disease, blank=True, help_text="Existing medical conditions")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"

    @property
    def bmi(self):
        """Calculate BMI"""
        height_m = self.height / 100
        return round(self.weight / (height_m ** 2), 2)

    @property
    def bmi_category(self):
        """Get BMI category"""
        bmi = self.bmi
        if bmi < 18.5:
            return "Underweight"
        elif 18.5 <= bmi < 25:
            return "Normal weight"
        elif 25 <= bmi < 30:
            return "Overweight"
        else:
            return "Obese"

    @property
    def bmr(self):
        """Calculate Basal Metabolic Rate using Mifflin-St Jeor Equation"""
        if self.gender == 'male':
            return round(10 * self.weight + 6.25 * self.height - 5 * self.age + 5, 0)
        else:
            return round(10 * self.weight + 6.25 * self.height - 5 * self.age - 161, 0)

    @property
    def daily_calories(self):
        """Calculate daily calorie needs based on activity level"""
        activity_multipliers = {
            'sedentary': 1.2,
            'light': 1.375,
            'moderate': 1.55,
            'active': 1.725,
            'very_active': 1.9,
        }
        return round(self.bmr * activity_multipliers.get(self.activity_level, 1.2), 0)


class HealthPrediction(models.Model):
    RISK_LEVEL_CHOICES = [
        ('low', 'Low Risk'),
        ('moderate', 'Moderate Risk'),
        ('high', 'High Risk'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    disease = models.ForeignKey(Disease, on_delete=models.CASCADE)
    risk_level = models.CharField(max_length=20, choices=RISK_LEVEL_CHOICES)
    risk_score = models.FloatField(help_text="Risk score from 0 to 100")
    prediction_factors = models.TextField(help_text="Factors contributing to the prediction")
    recommendations = models.TextField(help_text="Specific recommendations based on prediction")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.disease.name} ({self.risk_level})"

    class Meta:
        ordering = ['-created_at']


class BMICalculator(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    height = models.FloatField(help_text="Height in cm")
    weight = models.FloatField(help_text="Weight in kg")
    bmi = models.FloatField(help_text="Calculated BMI")
    category = models.CharField(max_length=20, help_text="BMI category")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - BMI: {self.bmi} ({self.category})"

    class Meta:
        ordering = ['-created_at']


class CalorieTracker(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    breakfast = models.FloatField(default=0, help_text="Calories consumed in breakfast")
    lunch = models.FloatField(default=0, help_text="Calories consumed in lunch")
    dinner = models.FloatField(default=0, help_text="Calories consumed in dinner")
    snacks = models.FloatField(default=0, help_text="Calories consumed in snacks")
    total_calories = models.FloatField(default=0, help_text="Total calories for the day")
    target_calories = models.FloatField(help_text="Target calories for the day")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - {self.date}: {self.total_calories} cal"

    class Meta:
        ordering = ['-date']
        unique_together = ['user', 'date']


class MealPlanner(models.Model):
    MEAL_TYPE_CHOICES = [
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
        ('snack', 'Snack'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    meal_type = models.CharField(max_length=20, choices=MEAL_TYPE_CHOICES)
    food_items = models.TextField(help_text="List of food items for this meal")
    calories = models.FloatField(default=0, help_text="Estimated calories for this meal")
    notes = models.TextField(blank=True, help_text="Additional notes or preparation instructions")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.date} {self.get_meal_type_display()}"

    class Meta:
        ordering = ['date', 'meal_type']
        unique_together = ['user', 'date', 'meal_type']


class WaterIntake(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    amount_ml = models.FloatField(help_text="Water intake in milliliters")
    time = models.TimeField(help_text="Time of water intake")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.date}: {self.amount_ml}ml"

    class Meta:
        ordering = ['-date', '-time']


class ExerciseTracker(models.Model):
    EXERCISE_TYPE_CHOICES = [
        ('cardio', 'Cardio'),
        ('strength', 'Strength Training'),
        ('flexibility', 'Flexibility'),
        ('sports', 'Sports'),
        ('other', 'Other'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    exercise_type = models.CharField(max_length=20, choices=EXERCISE_TYPE_CHOICES)
    exercise_name = models.CharField(max_length=100, help_text="Name of the exercise")
    duration_minutes = models.PositiveIntegerField(help_text="Duration in minutes")
    calories_burned = models.FloatField(default=0, help_text="Estimated calories burned")
    notes = models.TextField(blank=True, help_text="Additional notes about the exercise")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.date}: {self.exercise_name}"

    class Meta:
        ordering = ['-date', '-created_at']


class HealthTip(models.Model):
    TIP_CATEGORY_CHOICES = [
        ('general', 'General Health'),
        ('nutrition', 'Nutrition'),
        ('exercise', 'Exercise'),
        ('mental_health', 'Mental Health'),
        ('prevention', 'Disease Prevention'),
    ]

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=TIP_CATEGORY_CHOICES)
    content = models.TextField(help_text="Health tip content")
    is_featured = models.BooleanField(default=False, help_text="Feature this tip on homepage")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-is_featured', '-created_at']

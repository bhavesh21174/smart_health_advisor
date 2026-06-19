from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import date, datetime
from .models import (
    Disease, FoodRecommendation, UserProfile, HealthPrediction,
    BMICalculator, CalorieTracker, MealPlanner, WaterIntake, 
    ExerciseTracker, HealthTip
)
from .symptom_mapping import SYMPTOM_DISEASE_MAPPING
from .forms import CustomUserCreationForm, UserProfileForm, UserUpdateForm, ProfileUpdateForm

# Import ML predictor for advanced disease prediction
try:
    from .ml_predictor import predict_disease_ml, predict_disease_ensemble
    ML_AVAILABLE = True
except ImportError:
    ML_AVAILABLE = False


def home(request):
    """Home page with disease selection form"""
    diseases = Disease.objects.all().order_by('name')
    user_profile = None
    if request.user.is_authenticated:
        try:
            user_profile = UserProfile.objects.get(user=request.user)
        except UserProfile.DoesNotExist:
            pass
    return render(request, 'health_advisor/home.html', {'diseases': diseases, 'user_profile': user_profile})


def quick_actions(request):
    """Quick Actions page with all health tools"""
    return render(request, 'health_advisor/quick_actions.html')


def disease_advice(request, disease_id):
    """Show food recommendations for a specific disease"""
    disease = get_object_or_404(Disease, id=disease_id)
    
    recommended_foods = FoodRecommendation.objects.filter(
        disease=disease, 
        food_type='recommended'
    ).order_by('food_name')
    
    avoid_foods = FoodRecommendation.objects.filter(
        disease=disease, 
        food_type='avoid'
    ).order_by('food_name')
    
    context = {
        'disease': disease,
        'recommended_foods': recommended_foods,
        'avoid_foods': avoid_foods,
    }
    
    return render(request, 'health_advisor/disease_advice.html', context)


def symptom_checker(request):
    """Enhanced symptom checker using ML + Rule-based approach"""
    if request.method == 'POST':
        symptoms = request.POST.get('symptoms', '').lower()
        
        # Get rule-based predictions from CSV data
        rule_based_diseases = []
        found_diseases = set()
        
        for keyword, disease_name in SYMPTOM_DISEASE_MAPPING.items():
            if keyword in symptoms:
                disease = Disease.objects.filter(name=disease_name).first()
                if disease and disease.id not in found_diseases:
                    rule_based_diseases.append({
                        'disease': disease,
                        'source': 'Rule-based (CSV)',
                        'confidence': 'Match found'
                    })
                    found_diseases.add(disease.id)
        
        # Get ML predictions
        ml_predictions = []
        if ML_AVAILABLE:
            try:
                # Use ensemble prediction for best results
                ml_results = predict_disease_ensemble(symptoms, top_n=5)
                
                for pred in ml_results:
                    disease = Disease.objects.filter(name=pred['disease']).first()
                    if disease and disease.id not in found_diseases:
                        ml_predictions.append({
                            'disease': disease,
                            'source': f"ML Ensemble ({pred['model']})",
                            'confidence': f"{pred['confidence']:.1f}%",
                            'is_primary': pred['is_primary']
                        })
                        found_diseases.add(disease.id)
            except Exception as e:
                print(f"ML prediction error: {e}")
                messages.warning(request, 'ML prediction unavailable. Showing rule-based results only.')
        
        # Combine all predictions
        all_diseases = rule_based_diseases + ml_predictions
        
        # Sort by priority: ML primary > Rule-based > ML secondary
        all_diseases.sort(key=lambda x: (
            0 if x.get('is_primary', False) else 1,
            0 if x['source'] == 'Rule-based (CSV)' else 1
        ))
        
        return render(request, 'health_advisor/symptom_results.html', {
            'symptoms': symptoms,
            'possible_diseases': all_diseases,
            'ml_used': ML_AVAILABLE and len(ml_predictions) > 0
        })
    
    return render(request, 'health_advisor/symptom_checker.html')


# Authentication Views
def register(request):
    """User registration view"""
    if request.method == 'POST':
        user_form = CustomUserCreationForm(request.POST)
        profile_form = UserProfileForm(request.POST)
        
        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save()
            profile = profile_form.save(commit=False)
            profile.user = user
            profile.save()
            
            username = user_form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}! You can now log in.')
            return redirect('health_advisor:login')
    else:
        user_form = CustomUserCreationForm()
        profile_form = UserProfileForm()
    
    return render(request, 'health_advisor/register.html', {
        'user_form': user_form,
        'profile_form': profile_form
    })


def login_view(request):
    """User login view"""
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                return redirect('health_advisor:dashboard')
    else:
        form = AuthenticationForm()
    
    return render(request, 'health_advisor/login.html', {'form': form})


def logout_view(request):
    """User logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully!')
    return redirect('health_advisor:home')


@login_required
def dashboard(request):
    """User dashboard with predictions"""
    try:
        profile = request.user.userprofile
        predictions = HealthPrediction.objects.filter(user=request.user).order_by('-created_at')[:5]
        
        context = {
            'profile': profile,
            'predictions': predictions,
            'bmi_status': get_bmi_status(profile.bmi),
        }
        return render(request, 'health_advisor/dashboard.html', context)
    except UserProfile.DoesNotExist:
        messages.warning(request, 'Please complete your profile first.')
        return redirect('health_advisor:profile')


@login_required
def profile(request):
    """User profile management"""
    try:
        profile = request.user.userprofile
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(user=request.user)
    
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(request.POST, instance=profile)
        
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Your profile has been updated!')
            return redirect('health_advisor:dashboard')
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=profile)
    
    return render(request, 'health_advisor/profile.html', {
        'user_form': user_form,
        'profile_form': profile_form,
        'profile': profile
    })


@login_required
def health_prediction(request):
    """Generate health predictions based on user profile"""
    try:
        profile = request.user.userprofile
        predictions = generate_health_predictions(profile)
        
        # Save predictions to database
        for pred in predictions:
            HealthPrediction.objects.update_or_create(
                user=request.user,
                disease=pred['disease'],
                defaults={
                    'risk_level': pred['risk_level'],
                    'risk_score': pred['risk_score'],
                    'prediction_factors': pred['factors'],
                    'recommendations': pred['recommendations']
                }
            )
        
        messages.success(request, 'Health predictions generated successfully!')
        return redirect('health_advisor:dashboard')
    
    except UserProfile.DoesNotExist:
        messages.error(request, 'Please complete your profile first.')
        return redirect('health_advisor:profile')


def generate_health_predictions(profile):
    """Generate health predictions based on user profile data"""
    predictions = []
    
    # BMI-based predictions
    if profile.bmi >= 30:
        obesity_disease = Disease.objects.filter(name='Obesity').first()
        if obesity_disease:
            predictions.append({
                'disease': obesity_disease,
                'risk_level': 'high',
                'risk_score': min(85 + (profile.bmi - 30) * 2, 95),
                'factors': f"High BMI ({profile.bmi}), indicating obesity",
                'recommendations': "Focus on weight loss through diet and exercise. Consult a healthcare provider for a comprehensive weight management plan."
            })
    
    elif 25 <= profile.bmi < 30:
        obesity_disease = Disease.objects.filter(name='Obesity').first()
        heart_disease = Disease.objects.filter(name='Heart Disease').first()
        diabetes_disease = Disease.objects.filter(name='Diabetes').first()
        
        if obesity_disease:
            predictions.append({
                'disease': obesity_disease,
                'risk_level': 'moderate',
                'risk_score': 60 + (profile.bmi - 25) * 3,
                'factors': f"Overweight BMI ({profile.bmi})",
                'recommendations': "Adopt a balanced diet and regular exercise routine. Monitor weight regularly."
            })
        
        if heart_disease:
            predictions.append({
                'disease': heart_disease,
                'risk_level': 'moderate',
                'risk_score': 50 + (profile.bmi - 25) * 2,
                'factors': f"Overweight status increases heart disease risk",
                'recommendations': "Focus on heart-healthy foods, regular cardiovascular exercise, and stress management."
            })
        
        if diabetes_disease:
            predictions.append({
                'disease': diabetes_disease,
                'risk_level': 'moderate',
                'risk_score': 45 + (profile.bmi - 25) * 2,
                'factors': f"Overweight increases diabetes risk",
                'recommendations': "Maintain healthy weight, limit sugar intake, and exercise regularly."
            })
    
    # Age-based predictions
    if profile.age >= 50:
        osteoporosis_disease = Disease.objects.filter(name='Osteoporosis').first()
        if osteoporosis_disease and profile.gender == 'female':
            predictions.append({
                'disease': osteoporosis_disease,
                'risk_level': 'moderate',
                'risk_score': 55 + (profile.age - 50) * 0.5,
                'factors': f"Age {profile.age} and female gender increase osteoporosis risk",
                'recommendations': "Ensure adequate calcium and vitamin D intake. Include weight-bearing exercises in your routine."
            })
    
    # Activity level predictions
    if profile.activity_level in ['sedentary', 'light']:
        heart_disease = Disease.objects.filter(name='Heart Disease').first()
        diabetes_disease = Disease.objects.filter(name='Diabetes').first()
        
        if heart_disease:
            predictions.append({
                'disease': heart_disease,
                'risk_level': 'moderate' if profile.activity_level == 'light' else 'high',
                'risk_score': 50 if profile.activity_level == 'light' else 65,
                'factors': f"Sedentary lifestyle ({profile.get_activity_level_display()})",
                'recommendations': "Increase physical activity gradually. Aim for at least 150 minutes of moderate exercise per week."
            })
        
        if diabetes_disease:
            predictions.append({
                'disease': diabetes_disease,
                'risk_level': 'moderate',
                'risk_score': 45 if profile.activity_level == 'light' else 55,
                'factors': f"Low activity level affects insulin sensitivity",
                'recommendations': "Regular exercise improves insulin sensitivity. Start with daily walks and gradually increase intensity."
            })
    
    # Existing conditions analysis
    existing_conditions = profile.medical_conditions.all()
    for condition in existing_conditions:
        if condition.name == 'Diabetes':
            heart_disease = Disease.objects.filter(name='Heart Disease').first()
            if heart_disease:
                predictions.append({
                    'disease': heart_disease,
                    'risk_level': 'high',
                    'risk_score': 75,
                    'factors': "Existing diabetes increases cardiovascular risk",
                    'recommendations': "Strict blood sugar control, regular heart check-ups, and heart-healthy lifestyle are essential."
                })
    
    return predictions


def get_bmi_status(bmi):
    """Get BMI status with color coding"""
    if bmi < 18.5:
        return {'status': 'Underweight', 'color': 'warning'}
    elif 18.5 <= bmi < 25:
        return {'status': 'Normal', 'color': 'success'}
    elif 25 <= bmi < 30:
        return {'status': 'Overweight', 'color': 'warning'}
    else:
        return {'status': 'Obese', 'color': 'danger'}


# New Feature Views
@login_required
def bmi_calculator(request):
    """BMI Calculator feature"""
    if request.method == 'POST':
        height = float(request.POST.get('height'))
        weight = float(request.POST.get('weight'))
        
        # Calculate BMI
        height_m = height / 100
        bmi = round(weight / (height_m ** 2), 2)
        
        # Determine category
        if bmi < 18.5:
            category = 'Underweight'
        elif 18.5 <= bmi < 25:
            category = 'Normal weight'
        elif 25 <= bmi < 30:
            category = 'Overweight'
        else:
            category = 'Obese'
        
        # Save to database
        BMICalculator.objects.create(
            user=request.user,
            height=height,
            weight=weight,
            bmi=bmi,
            category=category
        )
        
        messages.success(request, f'Your BMI is {bmi} ({category})')
        
        context = {
            'bmi': bmi,
            'category': category,
            'height': height,
            'weight': weight,
            'bmi_status': get_bmi_status(bmi)
        }
        return render(request, 'health_advisor/bmi_result.html', context)
    
    # Get recent BMI calculations
    recent_bmis = BMICalculator.objects.filter(user=request.user).order_by('-created_at')[:5]
    
    return render(request, 'health_advisor/bmi_calculator.html', {'recent_bmis': recent_bmis})


@login_required
def calorie_tracker(request):
    """Calorie Tracker feature"""
    today = date.today()
    
    if request.method == 'POST':
        date_str = request.POST.get('date')
        if date_str:
            tracker_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        else:
            tracker_date = today
        
        breakfast = float(request.POST.get('breakfast', 0))
        lunch = float(request.POST.get('lunch', 0))
        dinner = float(request.POST.get('dinner', 0))
        snacks = float(request.POST.get('snacks', 0))
        target_calories = float(request.POST.get('target_calories', 2000))
        
        total_calories = breakfast + lunch + dinner + snacks
        
        # Update or create tracker
        tracker, created = CalorieTracker.objects.update_or_create(
            user=request.user,
            date=tracker_date,
            defaults={
                'breakfast': breakfast,
                'lunch': lunch,
                'dinner': dinner,
                'snacks': snacks,
                'total_calories': total_calories,
                'target_calories': target_calories
            }
        )
        
        if created:
            messages.success(request, 'Calorie tracker created successfully!')
        else:
            messages.success(request, 'Calorie tracker updated successfully!')
        
        return redirect('health_advisor:calorie_tracker')
    
    # Get today's tracker or recent ones
    try:
        today_tracker = CalorieTracker.objects.get(user=request.user, date=today)
        # Calculate progress percentage
        if today_tracker.target_calories > 0:
            progress_percentage = min((today_tracker.total_calories / today_tracker.target_calories) * 100, 100)
        else:
            progress_percentage = 0
        # Calculate remaining calories
        remaining_calories = today_tracker.target_calories - today_tracker.total_calories
    except CalorieTracker.DoesNotExist:
        today_tracker = None
        progress_percentage = 0
        remaining_calories = 0
    
    recent_trackers = CalorieTracker.objects.filter(user=request.user).order_by('-date')[:7]
    
    context = {
        'today_tracker': today_tracker,
        'recent_trackers': recent_trackers,
        'today': today,
        'progress_percentage': progress_percentage,
        'remaining_calories': remaining_calories
    }
    return render(request, 'health_advisor/calorie_tracker.html', context)


@login_required
def meal_planner(request):
    """Meal Planner feature"""
    if request.method == 'POST':
        date_str = request.POST.get('date')
        meal_type = request.POST.get('meal_type')
        food_items = request.POST.get('food_items')
        calories = float(request.POST.get('calories', 0))
        notes = request.POST.get('notes', '')
        
        if date_str:
            planner_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        else:
            planner_date = date.today()
        
        # Update or create meal plan
        meal_plan, created = MealPlanner.objects.update_or_create(
            user=request.user,
            date=planner_date,
            meal_type=meal_type,
            defaults={
                'food_items': food_items,
                'calories': calories,
                'notes': notes
            }
        )
        
        if created:
            messages.success(request, 'Meal plan created successfully!')
        else:
            messages.success(request, 'Meal plan updated successfully!')
        
        return redirect('health_advisor:meal_planner')
    
    # Get meal plans for today and week
    today = date.today()
    today_meals = MealPlanner.objects.filter(user=request.user, date=today).order_by('meal_type')
    week_meals = MealPlanner.objects.filter(user=request.user, date__gte=today, date__lte=today + timezone.timedelta(days=7)).order_by('date', 'meal_type')
    
    context = {
        'today_meals': today_meals,
        'week_meals': week_meals,
        'today': today
    }
    return render(request, 'health_advisor/meal_planner.html', context)


@login_required
def water_intake(request):
    """Water Intake Tracker feature"""
    if request.method == 'POST':
        amount_ml = float(request.POST.get('amount_ml'))
        time_str = request.POST.get('time')
        
        if time_str:
            intake_time = datetime.strptime(time_str, '%H:%M').time()
        else:
            intake_time = datetime.now().time()
        
        WaterIntake.objects.create(
            user=request.user,
            date=date.today(),
            amount_ml=amount_ml,
            time=intake_time
        )
        
        messages.success(request, f'Added {amount_ml}ml water intake!')
        return redirect('health_advisor:water_intake')
    
    # Get today's water intake
    today = date.today()
    today_intake = WaterIntake.objects.filter(user=request.user, date=today).order_by('-time')
    total_today = sum(intake.amount_ml for intake in today_intake)
    
    # Calculate progress percentage
    progress_percentage = min((total_today / 2000) * 100, 100)
    
    # Get weekly intake
    week_ago = today - timezone.timedelta(days=7)
    weekly_intake = WaterIntake.objects.filter(user=request.user, date__gte=week_ago).order_by('-date', '-time')
    
    context = {
        'today_intake': today_intake,
        'total_today': total_today,
        'weekly_intake': weekly_intake,
        'today': today,
        'progress_percentage': progress_percentage
    }
    return render(request, 'health_advisor/water_intake.html', context)


@login_required
def exercise_tracker(request):
    """Exercise Tracker feature"""
    if request.method == 'POST':
        date_str = request.POST.get('date')
        exercise_type = request.POST.get('exercise_type')
        exercise_name = request.POST.get('exercise_name')
        duration_minutes = int(request.POST.get('duration_minutes'))
        calories_burned = float(request.POST.get('calories_burned', 0))
        notes = request.POST.get('notes', '')
        
        if date_str:
            exercise_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        else:
            exercise_date = date.today()
        
        ExerciseTracker.objects.create(
            user=request.user,
            date=exercise_date,
            exercise_type=exercise_type,
            exercise_name=exercise_name,
            duration_minutes=duration_minutes,
            calories_burned=calories_burned,
            notes=notes
        )
        
        messages.success(request, f'Added {exercise_name} to your exercise log!')
        return redirect('health_advisor:exercise_tracker')
    
    # Get recent exercises
    today = date.today()
    today_exercises = ExerciseTracker.objects.filter(user=request.user, date=today).order_by('-created_at')
    recent_exercises = ExerciseTracker.objects.filter(user=request.user).order_by('-date', '-created_at')[:10]
    
    # Calculate stats
    total_duration_today = sum(ex.duration_minutes for ex in today_exercises)
    total_calories_today = sum(ex.calories_burned for ex in today_exercises)
    
    context = {
        'today_exercises': today_exercises,
        'recent_exercises': recent_exercises,
        'total_duration_today': total_duration_today,
        'total_calories_today': total_calories_today,
        'today': today
    }
    return render(request, 'health_advisor/exercise_tracker.html', context)


def health_tips(request):
    """Health Tips feature"""
    featured_tips = HealthTip.objects.filter(is_featured=True).order_by('-created_at')[:3]
    general_tips = HealthTip.objects.filter(category='general').order_by('-created_at')[:5]
    nutrition_tips = HealthTip.objects.filter(category='nutrition').order_by('-created_at')[:5]
    exercise_tips = HealthTip.objects.filter(category='exercise').order_by('-created_at')[:5]
    
    context = {
        'featured_tips': featured_tips,
        'general_tips': general_tips,
        'nutrition_tips': nutrition_tips,
        'exercise_tips': exercise_tips
    }
    return render(request, 'health_advisor/health_tips.html', context)

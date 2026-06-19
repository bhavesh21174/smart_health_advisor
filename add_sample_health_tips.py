#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_health_advisor.settings')
django.setup()

from health_advisor.models import HealthTip

def add_sample_health_tips():
    print('Adding sample health tips...')
    
    # Featured Tips
    HealthTip.objects.create(
        title="Stay Hydrated for Better Health",
        category="general",
        content="Drinking adequate water is essential for maintaining good health. Water helps regulate body temperature, lubricates joints, and helps transport nutrients throughout your body. Aim for at least 8 glasses (64 ounces) of water per day, more if you're physically active.",
        is_featured=True
    )
    
    HealthTip.objects.create(
        title="Balance Your Diet with Colorful Foods",
        category="nutrition",
        content="Eat a variety of colorful fruits and vegetables to ensure you get a wide range of vitamins and minerals. Different colors indicate different nutrients - red foods like tomatoes contain lycopene, orange foods like carrots have beta-carotene, and green leafy vegetables are rich in iron and calcium.",
        is_featured=True
    )
    
    HealthTip.objects.create(
        title="Start Your Day with Exercise",
        category="exercise",
        content="Morning exercise can boost your metabolism, improve your mood, and increase your energy levels throughout the day. Even 15-20 minutes of moderate exercise like walking, jogging, or yoga can make a significant difference in your overall health and productivity.",
        is_featured=True
    )
    
    # General Health Tips
    HealthTip.objects.create(
        title="Get Enough Quality Sleep",
        category="general",
        content="Quality sleep is crucial for physical and mental health. Adults should aim for 7-9 hours of sleep per night. Create a consistent sleep schedule, avoid screens before bedtime, and ensure your bedroom is dark, quiet, and cool for optimal rest."
    )
    
    HealthTip.objects.create(
        title="Practice Good Hand Hygiene",
        category="prevention",
        content="Wash your hands frequently with soap and water for at least 20 seconds, especially after using the bathroom, before eating, and after coughing or sneezing. Good hand hygiene is one of the most effective ways to prevent the spread of infections."
    )
    
    # Nutrition Tips
    HealthTip.objects.create(
        title="Choose Whole Grains Over Refined",
        category="nutrition",
        content="Whole grains like brown rice, quinoa, and whole wheat bread contain more fiber, vitamins, and minerals than refined grains. They help maintain stable blood sugar levels and support digestive health."
    )
    
    HealthTip.objects.create(
        title="Limit Added Sugars",
        category="nutrition",
        content="Excessive sugar consumption can lead to weight gain, diabetes, and heart disease. Read food labels carefully and choose products with less added sugar. Natural sugars from fruits are healthier alternatives."
    )
    
    HealthTip.objects.create(
        title="Include Healthy Fats",
        category="nutrition",
        content="Not all fats are bad! Include healthy fats from sources like avocados, nuts, seeds, and olive oil in your diet. These fats support brain health and help reduce inflammation."
    )
    
    # Exercise Tips
    HealthTip.objects.create(
        title="Mix Cardio and Strength Training",
        category="exercise",
        content="A balanced fitness routine should include both cardiovascular exercises (like running, swimming, or cycling) and strength training (like weightlifting or bodyweight exercises). Aim for at least 150 minutes of moderate cardio and 2 strength training sessions per week."
    )
    
    HealthTip.objects.create(
        title="Don't Forget Flexibility",
        category="exercise",
        content="Stretching and flexibility exercises improve range of motion, reduce injury risk, and relieve muscle tension. Include 10-15 minutes of stretching in your daily routine, especially before and after workouts."
    )
    
    HealthTip.objects.create(
        title="Listen to Your Body",
        category="exercise",
        content="Pay attention to your body's signals. Rest when you're tired, don't push through pain, and gradually increase intensity. Recovery is just as important as the workout itself for achieving fitness goals."
    )
    
    # Mental Health Tips
    HealthTip.objects.create(
        title="Practice Mindfulness Meditation",
        category="mental_health",
        content="Just 10 minutes of daily meditation can reduce stress, improve focus, and enhance emotional well-being. Find a quiet space, focus on your breath, and let thoughts pass without judgment."
    )
    
    HealthTip.objects.create(
        title="Connect with Others",
        category="mental_health",
        content="Social connections are vital for mental health. Maintain relationships with friends and family, join community groups, or volunteer. Meaningful connections provide emotional support and reduce feelings of loneliness."
    )
    
    print(f'Successfully added {HealthTip.objects.count()} health tips!')
    print('Featured tips: 3')
    print('General tips: 2') 
    print('Nutrition tips: 3')
    print('Exercise tips: 3')
    print('Mental health tips: 2')

if __name__ == '__main__':
    add_sample_health_tips()

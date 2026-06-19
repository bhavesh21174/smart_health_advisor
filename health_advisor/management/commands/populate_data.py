from django.core.management.base import BaseCommand
from health_advisor.models import Disease, FoodRecommendation


class Command(BaseCommand):
    help = 'Populate the database with sample disease and food recommendation data'

    def handle(self, *args, **options):
        # Clear existing data
        FoodRecommendation.objects.all().delete()
        Disease.objects.all().delete()
        
        # Create diseases
        diseases_data = [
            {
                'name': 'Diabetes',
                'description': 'Diabetes is a chronic disease that occurs when the pancreas is no longer able to make insulin, or when the body cannot make good use of the insulin it produces.',
                'health_tips': '• Monitor blood sugar levels regularly\n• Eat meals at consistent times\n• Exercise regularly (30 minutes daily)\n• Stay hydrated\n• Limit alcohol consumption\n• Get regular check-ups'
            },
            {
                'name': 'High Blood Pressure',
                'description': 'High blood pressure (hypertension) is a common condition in which the long-term force of the blood against your artery walls is high enough that it may eventually cause health problems.',
                'health_tips': '• Reduce sodium intake\n• Exercise regularly\n• Maintain a healthy weight\n• Limit alcohol\n• Quit smoking\n• Manage stress through meditation or yoga\n• Get adequate sleep (7-8 hours)'
            },
            {
                'name': 'High Cholesterol',
                'description': 'High cholesterol is a condition where you have too many lipids (fats) in your blood. It\'s primarily caused by eating fatty foods, not exercising enough, being overweight, smoking and drinking alcohol.',
                'health_tips': '• Eat heart-healthy foods\n• Exercise regularly\n• Quit smoking\n• Maintain a healthy weight\n• Drink alcohol in moderation\n• Include omega-3 fatty acids in your diet'
            },
            {
                'name': 'Acidity',
                'description': 'Acidity occurs when the gastric glands produce excess acid, which irritates the gastrointestinal lining and causes a burning sensation in the stomach and chest.',
                'health_tips': '• Eat smaller, frequent meals\n• Avoid lying down immediately after eating\n• Elevate your head while sleeping\n• Wear loose-fitting clothing\n• Maintain a healthy weight\n• Avoid trigger foods'
            }
        ]

        created_diseases = {}
        for disease_data in diseases_data:
            disease = Disease.objects.create(**disease_data)
            created_diseases[disease.name] = disease
            self.stdout.write(self.style.SUCCESS(f'Created disease: {disease.name}'))

        # Create food recommendations
        food_recommendations = [
            # Diabetes
            {'disease': 'Diabetes', 'food_name': 'Leafy greens', 'food_type': 'recommended'},
            {'disease': 'Diabetes', 'food_name': 'Whole grains', 'food_type': 'recommended'},
            {'disease': 'Diabetes', 'food_name': 'Lean proteins', 'food_type': 'recommended'},
            {'disease': 'Diabetes', 'food_name': 'Berries', 'food_type': 'recommended'},
            {'disease': 'Diabetes', 'food_name': 'Nuts and seeds', 'food_type': 'recommended'},
            {'disease': 'Diabetes', 'food_name': 'Sweet potatoes', 'food_type': 'recommended'},
            {'disease': 'Diabetes', 'food_name': 'White sugar', 'food_type': 'avoid'},
            {'disease': 'Diabetes', 'food_name': 'White bread', 'food_type': 'avoid'},
            {'disease': 'Diabetes', 'food_name': 'Sugary drinks', 'food_type': 'avoid'},
            {'disease': 'Diabetes', 'food_name': 'Processed foods', 'food_type': 'avoid'},
            {'disease': 'Diabetes', 'food_name': 'Fried foods', 'food_type': 'avoid'},
            
            # High Blood Pressure
            {'disease': 'High Blood Pressure', 'food_name': 'Bananas', 'food_type': 'recommended'},
            {'disease': 'High Blood Pressure', 'food_name': 'Leafy greens', 'food_type': 'recommended'},
            {'disease': 'High Blood Pressure', 'food_name': 'Berries', 'food_type': 'recommended'},
            {'disease': 'High Blood Pressure', 'food_name': 'Oatmeal', 'food_type': 'recommended'},
            {'disease': 'High Blood Pressure', 'food_name': 'Yogurt', 'food_type': 'recommended'},
            {'disease': 'High Blood Pressure', 'food_name': 'Salmon', 'food_type': 'recommended'},
            {'disease': 'High Blood Pressure', 'food_name': 'Salty foods', 'food_type': 'avoid'},
            {'disease': 'High Blood Pressure', 'food_name': 'Processed meats', 'food_type': 'avoid'},
            {'disease': 'High Blood Pressure', 'food_name': 'Canned soups', 'food_type': 'avoid'},
            {'disease': 'High Blood Pressure', 'food_name': 'Pickles', 'food_type': 'avoid'},
            {'disease': 'High Blood Pressure', 'food_name': 'Frozen pizza', 'food_type': 'avoid'},
            
            # High Cholesterol
            {'disease': 'High Cholesterol', 'food_name': 'Oats', 'food_type': 'recommended'},
            {'disease': 'High Cholesterol', 'food_name': 'Barley', 'food_type': 'recommended'},
            {'disease': 'High Cholesterol', 'food_name': 'Nuts', 'food_type': 'recommended'},
            {'disease': 'High Cholesterol', 'food_name': 'Avocados', 'food_type': 'recommended'},
            {'disease': 'High Cholesterol', 'food_name': 'Olive oil', 'food_type': 'recommended'},
            {'disease': 'High Cholesterol', 'food_name': 'Fatty fish', 'food_type': 'recommended'},
            {'disease': 'High Cholesterol', 'food_name': 'Fried foods', 'food_type': 'avoid'},
            {'disease': 'High Cholesterol', 'food_name': 'Red meat', 'food_type': 'avoid'},
            {'disease': 'High Cholesterol', 'food_name': 'Full-fat dairy', 'food_type': 'avoid'},
            {'disease': 'High Cholesterol', 'food_name': 'Baked goods', 'food_type': 'avoid'},
            {'disease': 'High Cholesterol', 'food_name': 'Shellfish', 'food_type': 'avoid'},
            
            # Acidity
            {'disease': 'Acidity', 'food_name': 'Bananas', 'food_type': 'recommended'},
            {'disease': 'Acidity', 'food_name': 'Melons', 'food_type': 'recommended'},
            {'disease': 'Acidity', 'food_name': 'Oatmeal', 'food_type': 'recommended'},
            {'disease': 'Acidity', 'food_name': 'Green vegetables', 'food_type': 'recommended'},
            {'disease': 'Acidity', 'food_name': 'Ginger', 'food_type': 'recommended'},
            {'disease': 'Acidity', 'food_name': 'Yogurt', 'food_type': 'recommended'},
            {'disease': 'Acidity', 'food_name': 'Citrus fruits', 'food_type': 'avoid'},
            {'disease': 'Acidity', 'food_name': 'Tomatoes', 'food_type': 'avoid'},
            {'disease': 'Acidity', 'food_name': 'Spicy foods', 'food_type': 'avoid'},
            {'disease': 'Acidity', 'food_name': 'Chocolate', 'food_type': 'avoid'},
            {'disease': 'Acidity', 'food_name': 'Coffee', 'food_type': 'avoid'},
            {'disease': 'Acidity', 'food_name': 'Alcohol', 'food_type': 'avoid'},
        ]

        for food_data in food_recommendations:
            disease = created_diseases[food_data['disease']]
            FoodRecommendation.objects.create(
                disease=disease,
                food_name=food_data['food_name'],
                food_type=food_data['food_type']
            )
            self.stdout.write(self.style.SUCCESS(
                f"Added {food_data['food_name']} ({food_data['food_type']}) for {food_data['disease']}"
            ))

        self.stdout.write(self.style.SUCCESS('Database populated successfully!'))

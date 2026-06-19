import csv
import os
from django.core.management.base import BaseCommand
from django.db import transaction
from health_advisor.models import Disease, FoodRecommendation


class Command(BaseCommand):
    help = 'Import diseases, food recommendations, and symptoms from CSV files'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Clear existing data before importing',
        )

    def handle(self, *args, **options):
        # Get the base directory
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
        
        if options['clear']:
            self.stdout.write('Clearing existing data...')
            FoodRecommendation.objects.all().delete()
            Disease.objects.all().delete()

        # Health tips for each disease
        health_tips = {
            'Diabetes': '• Monitor blood sugar levels regularly\n• Eat meals at consistent times\n• Exercise regularly (30 minutes daily)\n• Stay hydrated\n• Limit alcohol consumption\n• Get regular check-ups',
            'Hypertension': '• Reduce sodium intake\n• Exercise regularly\n• Maintain a healthy weight\n• Limit alcohol\n• Quit smoking\n• Manage stress through meditation or yoga\n• Get adequate sleep (7-8 hours)',
            'Heart Disease': '• Eat heart-healthy foods low in saturated fat\n• Exercise regularly as approved by doctor\n• Quit smoking immediately\n• Maintain healthy weight\n• Control blood pressure and cholesterol\n• Manage stress effectively\n• Take medications as prescribed',
            'High Cholesterol': '• Eat heart-healthy foods\n• Exercise regularly\n• Quit smoking\n• Maintain a healthy weight\n• Drink alcohol in moderation\n• Include omega-3 fatty acids in your diet\n• Limit saturated and trans fats',
            'Obesity': '• Create a calorie deficit through diet and exercise\n• Eat smaller, more frequent meals\n• Include plenty of vegetables and fruits\n• Exercise at least 150 minutes per week\n• Stay hydrated with water\n• Get adequate sleep (7-9 hours)\n• Seek professional guidance if needed',
            'Anemia': '• Eat iron-rich foods like spinach, red meat, beans\n• Include vitamin C to improve iron absorption\n• Take iron supplements as prescribed\n• Avoid tea/coffee with meals\n• Eat folate-rich foods\n• Get regular blood tests\n• Rest when feeling fatigued',
            'Acidity': '• Eat smaller, frequent meals\n• Avoid lying down immediately after eating\n• Elevate your head while sleeping\n• Wear loose-fitting clothing\n• Maintain a healthy weight\n• Avoid trigger foods\n• Drink plenty of water between meals',
            'Asthma': '• Avoid asthma triggers like dust, smoke, pollen\n• Use inhalers as prescribed\n• Exercise regularly but with proper precautions\n• Maintain clean indoor air\n• Manage stress levels\n• Get flu shots annually\n• Keep emergency medications accessible',
            'Kidney Stones': '• Drink plenty of water (8-10 glasses daily)\n• Limit sodium intake\n• Reduce oxalate-rich foods if prone to stones\n• Maintain healthy weight\n• Limit animal protein\n• Get adequate calcium from food sources\n• Avoid excessive vitamin C supplements',
            'Liver Disease': '• Avoid alcohol completely\n• Eat balanced, nutritious meals\n• Maintain healthy weight\n• Avoid raw or undercooked shellfish\n• Limit salt intake\n• Get vaccinated for hepatitis\n• Take medications only as prescribed',
            'Gastritis': '• Eat smaller, frequent meals\n• Avoid spicy, acidic, and fried foods\n• Quit smoking and limit alcohol\n• Manage stress effectively\n• Eat slowly and chew thoroughly\n• Stay hydrated but avoid large amounts during meals\n• Consider probiotic foods',
            'Arthritis': '• Exercise regularly with low-impact activities\n• Maintain healthy weight to reduce joint stress\n• Eat anti-inflammatory foods\n• Apply heat/cold therapy as needed\n• Get adequate rest\n• Use assistive devices when necessary\n• Take medications as prescribed',
            'Thyroid Disorder': '• Take thyroid medication as prescribed\n• Eat balanced meals with adequate iodine\n• Avoid soy products around medication time\n• Exercise regularly\n• Manage stress levels\n• Get regular thyroid function tests\n• Maintain consistent sleep schedule',
            'PCOS': '• Maintain healthy weight through diet and exercise\n• Eat low-glycemic index foods\n• Include regular physical activity\n• Manage stress levels\n• Get adequate sleep\n• Consider medications as prescribed\n• Regular medical check-ups important',
            'Migraine': '• Identify and avoid personal triggers\n• Maintain regular sleep schedule\n• Stay hydrated\n• Manage stress through relaxation techniques\n• Exercise regularly\n• Keep a headache diary\n• Take medications as prescribed at first sign',
            'Depression': '• Seek professional help and therapy\n• Exercise regularly (30 minutes daily)\n• Maintain regular sleep schedule\n• Eat balanced, nutritious meals\n• Stay connected with supportive people\n• Practice stress management techniques\n• Take medications as prescribed',
            'Constipation': '• Increase fiber intake gradually\n• Drink plenty of water (8 glasses daily)\n• Exercise regularly\n• Establish regular bathroom routine\n• Include probiotic foods\n• Limit processed foods\n• Consider natural remedies like prunes',
            'Diarrhea': '• Stay hydrated with clear fluids\n• Eat bland foods (BRAT diet)\n• Avoid dairy, caffeine, and spicy foods\n• Rest and avoid strenuous activity\n• Gradually reintroduce normal foods\n• Consider probiotics\n• Seek medical help if severe or prolonged',
            'Flu': '• Get plenty of rest\n• Stay hydrated with fluids\n• Eat nutritious, easy-to-digest foods\n• Manage fever with appropriate medications\n• Use humidifier for congestion\n• Isolate to prevent spreading\n• Seek medical care if symptoms worsen',
            'Osteoporosis': '• Ensure adequate calcium and vitamin D intake\n• Do weight-bearing exercises regularly\n• Maintain healthy body weight\n• Quit smoking and limit alcohol\n• Prevent falls at home\n• Get regular bone density tests\n• Take medications as prescribed'
        }

        try:
            with transaction.atomic():
                # Import diseases
                diseases_file = os.path.join(base_dir, 'diseases.csv')
                disease_map = {}
                
                self.stdout.write('Importing diseases...')
                with open(diseases_file, 'r', encoding='utf-8') as file:
                    reader = csv.DictReader(file)
                    for row in reader:
                        disease_name = row['disease'].strip()
                        disease, created = Disease.objects.get_or_create(
                            name=disease_name,
                            defaults={
                                'description': row['description'].strip(),
                                'health_tips': health_tips.get(disease_name, 'Consult with a healthcare professional for personalized advice.')
                            }
                        )
                        disease_map[int(row['id'])] = disease
                        if created:
                            self.stdout.write(self.style.SUCCESS(f'Created disease: {disease_name}'))
                        else:
                            self.stdout.write(self.style.WARNING(f'Disease already exists: {disease_name}'))

                # Import food recommendations
                foods_file = os.path.join(base_dir, 'foods.csv')
                self.stdout.write('Importing food recommendations...')
                
                with open(foods_file, 'r', encoding='utf-8') as file:
                    reader = csv.DictReader(file)
                    for row in reader:
                        disease_id = int(row['disease_id'])
                        if disease_id in disease_map:
                            FoodRecommendation.objects.get_or_create(
                                disease=disease_map[disease_id],
                                food_name=row['food'].strip(),
                                food_type=row['type'].strip(),
                                defaults={}
                            )
                            self.stdout.write(self.style.SUCCESS(
                                f"Added {row['food']} ({row['type']}) for {disease_map[disease_id].name}"
                            ))

                # Store symptoms data for the views
                symptoms_file = os.path.join(base_dir, 'symptoms.csv')
                symptoms_data = []
                
                self.stdout.write('Processing symptoms data...')
                with open(symptoms_file, 'r', encoding='utf-8') as file:
                    reader = csv.DictReader(file)
                    for row in reader:
                        symptoms_data.append({
                            'symptom': row['symptom'].strip().lower(),
                            'disease': row['possible_disease'].strip()
                        })

                # Create a simple text file with symptoms for the symptom checker
                symptoms_text_file = os.path.join(base_dir, 'symptoms_data.txt')
                with open(symptoms_text_file, 'w', encoding='utf-8') as file:
                    for symptom_data in symptoms_data:
                        file.write(f"{symptom_data['symptom']}|{symptom_data['disease']}\n")

                self.stdout.write(self.style.SUCCESS(
                    f'Successfully imported {len(disease_map)} diseases and food recommendations!'
                ))
                self.stdout.write(self.style.SUCCESS(
                    f'Processed {len(symptoms_data)} symptom mappings!'
                ))

        except FileNotFoundError as e:
            self.stdout.write(self.style.ERROR(f'CSV file not found: {e}'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error importing data: {e}'))

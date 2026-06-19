import csv
import os
from django.core.management.base import BaseCommand
from health_advisor.models import Disease


class Command(BaseCommand):
    help = 'Load symptoms from CSV and create a comprehensive mapping file'

    def handle(self, *args, **options):
        # Get the base directory
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
        
        # Read symptoms CSV
        symptoms_file = os.path.join(base_dir, 'symptoms.csv')
        symptom_mapping = {}
        
        self.stdout.write('Loading symptoms from CSV...')
        
        with open(symptoms_file, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                symptom = row['symptom'].strip().lower()
                disease = row['possible_disease'].strip()
                symptom_mapping[symptom] = disease
        
        # Create a Python file with the mapping
        mapping_file = os.path.join(base_dir, 'health_advisor', 'symptom_mapping.py')
        
        with open(mapping_file, 'w', encoding='utf-8') as file:
            file.write('# Auto-generated symptom mapping\n')
            file.write('SYMPTOM_DISEASE_MAPPING = {\n')
            
            for symptom, disease in symptom_mapping.items():
                file.write(f'    \'{symptom}\': \'{disease}\',\n')
            
            file.write('}\n')
        
        self.stdout.write(self.style.SUCCESS(f'Created symptom mapping with {len(symptom_mapping)} entries'))
        self.stdout.write(self.style.SUCCESS(f'Mapping file saved to: {mapping_file}'))
        
        # Print some examples
        self.stdout.write('\nExample mappings:')
        count = 0
        for symptom, disease in symptom_mapping.items():
            if count < 5:
                self.stdout.write(f'  {symptom} -> {disease}')
                count += 1
            else:
                break

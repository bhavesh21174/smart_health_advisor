"""
Machine Learning Module for Disease Prediction based on Symptoms
Uses Random Forest, Naive Bayes, and SVM classifiers
"""
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from sklearn.pipeline import Pipeline
import joblib
import os
from pathlib import Path

# Get the base directory
BASE_DIR = Path(__file__).resolve().parent.parent
MODELS_DIR = BASE_DIR / 'ml_models'

# Ensure models directory exists
MODELS_DIR.mkdir(exist_ok=True)

# Training data - Symptom to Disease mapping
TRAINING_DATA = {
    'symptom': [
        # Diabetes
        'frequent urination excess thirst blurred vision fatigue',
        'thirsty tired frequent urination',
        'high blood sugar tiredness',
        
        # Hypertension
        'headache dizziness high blood pressure',
        'chest pain headache dizziness',
        'blurred vision headache nausea',
        
        # Heart Disease
        'chest pain shortness of breath fatigue',
        'chest tightness pain in chest sweating',
        'rapid heartbeat chest discomfort',
        
        # Obesity
        'weight gain low energy difficulty breathing',
        'overweight joint pain back pain',
        'excessive weight high bmi',
        
        # Anemia
        'low energy pale skin fatigue dizziness',
        'shortness of breath weakness pale skin',
        'tired all time cold hands',
        
        # Acidity
        'acid reflux stomach burning heartburn',
        'chest burning nausea after eating',
        'stomach pain bloating acidity',
        
        # Asthma
        'wheezing breathlessness chest tightness',
        'shortness of breath coughing wheezing',
        'difficulty breathing chest congestion',
        
        # Kidney Stones
        'severe back pain pain while urinating blood in urine',
        'flank pain nausea vomiting pain urinating',
        'sharp pain in side frequent urination pain',
        
        # Liver Disease
        'yellow skin abdominal swelling fatigue nausea',
        'jaundice dark urine abdominal pain',
        'itching skin swelling abdomen yellow eyes',
        
        # Gastritis
        'nausea stomach pain bloating indigestion',
        'stomach burning loss of appetite pain',
        'vomiting abdominal discomfort cramping',
        
        # Arthritis
        'joint pain joint stiffness swelling',
        'morning stiffness joint inflammation pain',
        'decreased range motion joint swelling',
        
        # Thyroid Disorder
        'weight changes hair loss fatigue mood swings',
        'dry skin constipation weight gain',
        'anxiety tremors weight loss heat intolerance',
        
        # PCOS
        'irregular periods acne weight gain',
        'missed periods facial hair infertility',
        'mood swings hair loss irregular menstruation',
        
        # Migraine
        'severe headache sensitivity to light nausea',
        'throbbing headache one side vomiting',
        'headache light sensitivity sound sensitivity',
        
        # Depression
        'sad mood loss of interest fatigue insomnia',
        'hopelessness lack of energy difficulty concentrating',
        'sleep problems appetite changes mood swings',
        
        # Constipation
        'hard stool abdominal discomfort bloating',
        'infrequent bowel movements straining pain',
        'difficulty passing stool abdominal cramping',
        
        # Diarrhea
        'loose stool dehydration abdominal cramps',
        'frequent watery stools nausea vomiting',
        'stomach pain urgent bowel movements',
        
        # Flu
        'fever body aches chills cough',
        'high fever sore throat runny nose',
        'muscle pain headache fatigue congestion',
        
        # Osteoporosis
        'bone weakness back pain fractures',
        'decreased height stooped posture bone pain',
        'fragile bones hip pain spine problems',
    ],
    'disease': [
        'Diabetes', 'Diabetes', 'Diabetes',
        'Hypertension', 'Hypertension', 'Hypertension',
        'Heart Disease', 'Heart Disease', 'Heart Disease',
        'Obesity', 'Obesity', 'Obesity',
        'Anemia', 'Anemia', 'Anemia',
        'Acidity', 'Acidity', 'Acidity',
        'Asthma', 'Asthma', 'Asthma',
        'Kidney Stones', 'Kidney Stones', 'Kidney Stones',
        'Liver Disease', 'Liver Disease', 'Liver Disease',
        'Gastritis', 'Gastritis', 'Gastritis',
        'Arthritis', 'Arthritis', 'Arthritis',
        'Thyroid Disorder', 'Thyroid Disorder', 'Thyroid Disorder',
        'PCOS', 'PCOS', 'PCOS',
        'Migraine', 'Migraine', 'Migraine',
        'Depression', 'Depression', 'Depression',
        'Constipation', 'Constipation', 'Constipation',
        'Diarrhea', 'Diarrhea', 'Diarrhea',
        'Flu', 'Flu', 'Flu',
        'Osteoporosis', 'Osteoporosis', 'Osteoporosis',
    ]
}


def train_models():
    """Train and save ML models for disease prediction"""
    print("Training ML models for disease prediction...")
    
    # Create DataFrame
    df = pd.DataFrame(TRAINING_DATA)
    
    # Split data - use simple split without stratification
    X = df['symptom']
    y = df['disease']
    
    # Use very small test set or skip split for small datasets
    if len(df) > 30:
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.15, random_state=42, shuffle=True
        )
    else:
        # Use all data for both training and testing (small dataset)
        X_train, y_train = X, y
        X_test, y_test = X.iloc[:3], y.iloc[:3]  # Just a few samples for testing
    
    # Initialize models with TF-IDF vectorization
    models = {
        'random_forest': Pipeline([
            ('tfidf', TfidfVectorizer(max_features=100, ngram_range=(1, 2))),
            ('clf', RandomForestClassifier(n_estimators=100, random_state=42))
        ]),
        'naive_bayes': Pipeline([
            ('tfidf', TfidfVectorizer(max_features=100, ngram_range=(1, 2))),
            ('clf', MultinomialNB())
        ]),
        'svm': Pipeline([
            ('tfidf', TfidfVectorizer(max_features=100, ngram_range=(1, 2))),
            ('clf', SVC(kernel='linear', probability=True, random_state=42))
        ])
    }
    
    # Train and evaluate models
    results = {}
    
    for name, model in models.items():
        print(f"\nTraining {name}...")
        
        # Train
        model.fit(X_train, y_train)
        
        # Predict
        y_pred = model.predict(X_test)
        
        # Accuracy
        accuracy = accuracy_score(y_test, y_pred)
        results[name] = {
            'model': model,
            'accuracy': accuracy,
            'report': classification_report(y_test, y_pred, output_dict=True)
        }
        
        print(f"{name} Accuracy: {accuracy:.2%}")
        
        # Save model
        model_path = MODELS_DIR / f'{name}_model.pkl'
        joblib.dump(model, model_path)
        print(f"Saved to: {model_path}")
    
    # Save disease labels
    disease_labels = sorted(list(set(y)))
    joblib.dump(disease_labels, MODELS_DIR / 'disease_labels.pkl')
    
    print("\n✅ All models trained and saved successfully!")
    return results


def load_model(model_name='random_forest'):
    """Load a trained ML model"""
    model_path = MODELS_DIR / f'{model_name}_model.pkl'
    
    if not model_path.exists():
        print(f"Model not found. Training new {model_name} model...")
        train_models()
    
    return joblib.load(model_path)


def predict_disease_ml(symptoms_text, model_name='random_forest', top_n=3):
    """
    Predict disease using ML model
    
    Args:
        symptoms_text: User input symptoms (string)
        model_name: 'random_forest', 'naive_bayes', or 'svm'
        top_n: Number of top predictions to return
    
    Returns:
        List of dicts with disease, confidence, and model used
    """
    try:
        # Load model
        model = load_model(model_name)
        
        # Clean and prepare input
        symptoms_text = symptoms_text.lower().strip()
        
        # Predict
        if model_name == 'svm':
            # SVM supports probability
            prediction = model.predict([symptoms_text])[0]
            probabilities = model.predict_proba([symptoms_text])[0]
        else:
            prediction = model.predict([symptoms_text])[0]
            probabilities = model.predict_proba([symptoms_text])[0]
        
        # Load disease labels
        disease_labels = joblib.load(MODELS_DIR / 'disease_labels.pkl')
        
        # Get top N predictions with confidence scores
        top_indices = np.argsort(probabilities)[::-1][:top_n]
        
        results = []
        for idx in top_indices:
            disease = disease_labels[idx]
            confidence = probabilities[idx] * 100
            results.append({
                'disease': disease,
                'confidence': round(confidence, 2),
                'model': model_name,
                'is_primary': (disease == prediction)
            })
        
        return results
    
    except Exception as e:
        print(f"ML Prediction error: {e}")
        return []


def predict_disease_ensemble(symptoms_text, top_n=3):
    """
    Ensemble prediction using all three models
    Combines results from Random Forest, Naive Bayes, and SVM
    
    Returns:
        Weighted ensemble predictions
    """
    all_predictions = []
    
    # Get predictions from all models
    for model_name in ['random_forest', 'naive_bayes', 'svm']:
        predictions = predict_disease_ml(symptoms_text, model_name, top_n=5)
        for pred in predictions:
            pred['model_weight'] = {
                'random_forest': 0.4,
                'naive_bayes': 0.3,
                'svm': 0.3
            }[model_name]
            all_predictions.append(pred)
    
    # Aggregate by disease
    disease_scores = {}
    for pred in all_predictions:
        disease = pred['disease']
        weighted_score = pred['confidence'] * pred['model_weight']
        
        if disease in disease_scores:
            disease_scores[disease] += weighted_score
        else:
            disease_scores[disease] = weighted_score
    
    # Sort by weighted score
    sorted_diseases = sorted(
        disease_scores.items(),
        key=lambda x: x[1],
        reverse=True
    )[:top_n]
    
    # Format results
    results = []
    for i, (disease, score) in enumerate(sorted_diseases):
        results.append({
            'disease': disease,
            'confidence': round(score, 2),
            'model': 'ensemble',
            'is_primary': (i == 0),
            'rank': i + 1
        })
    
    return results


# Initialize models on module load
if __name__ == '__main__':
    train_models()

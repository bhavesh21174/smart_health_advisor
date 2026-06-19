# ML Model Development Phases for Nutrifact Project

## 1. DATA SPLITTING PHASE

### 1.1 Data Collection & Preparation
```
Data Sources:
├── diseases.csv          (Disease information)
├── foods.csv             (Food recommendations)
├── symptoms.csv          (Symptom mappings)
├── User profiles         (Age, weight, height, health conditions)
├── Calorie tracking data (User meal logs)
└── BMI records           (Historical BMI data)
```

### 1.2 Data Preprocessing
```python
# Data Cleaning
- Handle missing values
- Remove duplicates
- Normalize text data
- Encode categorical variables

# Feature Engineering
- Create symptom vectors
- Generate food nutrition scores
- Calculate BMI categories
- Encode disease severity levels
```

### 1.3 Data Splitting Strategy
```python
# Split Ratios
Total Dataset: 100%
├── Training Set: 70%  (Model learning)
├── Validation Set: 15% (Hyperparameter tuning)
└── Testing Set: 15%   (Final evaluation)

# Splitting Methods
1. Random Splitting
   - sklearn.model_selection.train_test_split()
   - Random state for reproducibility

2. Stratified Splitting
   - Maintain disease distribution
   - Ensure all conditions represented

3. Time-based Splitting (for user data)
   - Training: Historical data
   - Testing: Recent data
```

---

## 2. ML MODEL SELECTION PHASE

### 2.1 Problem Analysis
```
Project Use Cases:
├── Classification Tasks
│   ├── Disease prediction from symptoms
│   ├── Food recommendation matching
│   └── BMI category classification
│
├── Recommendation Tasks
│   ├── Personalized food suggestions
│   ├── Meal plan generation
│   └── Diet optimization
│
└── Regression Tasks
    ├── Calorie requirement prediction
    ├── Weight prediction
    └── BMI forecasting
```

### 2.2 Model Selection Matrix

| Model | Use Case | Pros | Cons |
|-------|----------|------|------|
| **Naive Bayes** | Disease from symptoms | Fast, works with small data | Assumes independence |
| **Random Forest** | Food recommendation | Handles non-linear, feature importance | Can overfit |
| **SVM** | BMI classification | Good for high dimensions | Slow with large data |
| **K-Means** | User segmentation | Unsupervised clustering | Requires K selection |
| **Neural Network** | Complex pattern matching | High accuracy | Needs more data |
| **Decision Tree** | Rule-based recommendations | Interpretable | Prone to overfitting |

### 2.3 Selected Models for Nutrifact

```python
# 1. SYMPTOM CHECKER MODEL
Model: Multinomial Naive Bayes
Purpose: Predict disease from symptoms
Features: Symptom keywords (binary vectors)
Output: Disease probability distribution

# 2. FOOD RECOMMENDATION MODEL  
Model: Random Forest Classifier
Purpose: Match foods to health conditions
Features: Disease type, food nutrients, user profile
Output: Recommended/Avoid food lists

# 3. BMI PREDICTION MODEL
Model: Support Vector Machine (SVM)
Purpose: Classify BMI categories
Features: Height, weight, age, gender
Output: BMI category (Underweight/Normal/Overweight/Obese)

# 4. CALORIE PREDICTION MODEL
Model: Linear Regression
Purpose: Predict daily calorie needs
Features: Age, weight, height, activity level, goal
Output: Recommended daily calories
```

---

## 3. MODEL TRAINING PHASE

### 3.1 Training Pipeline

```python
Phase 1: Data Loading
├── Load preprocessed datasets
├── Split into train/validation sets
└── Initialize model instances

Phase 2: Feature Preparation
├── Extract symptom vectors
├── Encode categorical features
├── Normalize numerical features
└── Create feature matrices (X) and targets (y)

Phase 3: Model Training
├── Fit model on training data
├── Hyperparameter tuning
├── Cross-validation
└── Save best model parameters
```

### 3.2 Training Configuration

```python
# Naive Bayes Training
from sklearn.naive_bayes import MultinomialNB

nb_model = MultinomialNB(alpha=1.0)  # Laplace smoothing
nb_model.fit(X_train_symptoms, y_train_diseases)

# Random Forest Training
from sklearn.ensemble import RandomForestClassifier

rf_model = RandomForestClassifier(
    n_estimators=100,
    max_depth=10,
    random_state=42
)
rf_model.fit(X_train_foods, y_train_recommendations)

# SVM Training
from sklearn.svm import SVC

svm_model = SVC(
    kernel='rbf',
    C=1.0,
    gamma='scale'
)
svm_model.fit(X_train_bmi, y_train_categories)

# Linear Regression Training
from sklearn.linear_model import LinearRegression

lr_model = LinearRegression()
lr_model.fit(X_train_profile, y_train_calories)
```

### 3.3 Training Metrics Tracking
```python
Metrics to Monitor:
├── Accuracy
├── Precision
├── Recall
├── F1-Score
├── Confusion Matrix
└── ROC-AUC (for classification)
```

---

## 4. MODEL TESTING PHASE

### 4.1 Testing Pipeline

```python
Phase 1: Model Loading
├── Load trained models
├── Load test dataset
└── Initialize evaluation metrics

Phase 2: Prediction Generation
├── Generate predictions on test set
├── Calculate confidence scores
└── Store prediction results

Phase 3: Performance Evaluation
├── Compare predictions vs actual
├── Calculate accuracy metrics
├── Generate confusion matrices
└── Analyze error patterns
```

### 4.2 Testing Implementation

```python
# 1. Naive Bayes Testing (Symptom Checker)
from sklearn.metrics import accuracy_score, classification_report

y_pred_symptoms = nb_model.predict(X_test_symptoms)
accuracy_nb = accuracy_score(y_test_diseases, y_pred_symptoms)
print(f"Symptom Checker Accuracy: {accuracy_nb:.2f}")
print(classification_report(y_test_diseases, y_pred_symptoms))

# 2. Random Forest Testing (Food Recommendation)
y_pred_foods = rf_model.predict(X_test_foods)
accuracy_rf = accuracy_score(y_test_recommendations, y_pred_foods)
print(f"Food Recommendation Accuracy: {accuracy_rf:.2f}")

# Feature Importance
feature_importance = rf_model.feature_importances_

# 3. SVM Testing (BMI Classification)
y_pred_bmi = svm_model.predict(X_test_bmi)
accuracy_svm = accuracy_score(y_test_categories, y_pred_bmi)
print(f"BMI Classification Accuracy: {accuracy_svm:.2f}")

# 4. Linear Regression Testing (Calorie Prediction)
from sklearn.metrics import mean_squared_error, r2_score

y_pred_calories = lr_model.predict(X_test_profile)
mse = mean_squared_error(y_test_calories, y_pred_calories)
r2 = r2_score(y_test_calories, y_pred_calories)
print(f"Calorie Prediction R² Score: {r2:.2f}")
```

### 4.3 Test Results Analysis

```python
Evaluation Metrics Summary:

Classification Models:
├── Accuracy: (Correct predictions / Total)
├── Precision: (True Positives / Predicted Positives)
├── Recall: (True Positives / Actual Positives)
└── F1-Score: Harmonic mean of Precision & Recall

Regression Models:
├── Mean Squared Error (MSE)
├── Root Mean Squared Error (RMSE)
├── Mean Absolute Error (MAE)
└── R² Score (Coefficient of determination)
```

---

## 5. MODEL DEPLOYMENT INTEGRATION

### 5.1 Django Integration Plan
```python
# Create ml_models.py in health_advisor app

import joblib
from django.conf import settings

class MLModelManager:
    def __init__(self):
        self.symptom_model = joblib.load('models/symptom_nb_model.pkl')
        self.food_model = joblib.load('models/food_rf_model.pkl')
        self.bmi_model = joblib.load('models/bmi_svm_model.pkl')
        self.calorie_model = joblib.load('models/calorie_lr_model.pkl')
    
    def predict_disease(self, symptoms):
        return self.symptom_model.predict(symptoms)
    
    def recommend_foods(self, disease_profile):
        return self.food_model.predict(disease_profile)
    
    def classify_bmi(self, user_metrics):
        return self.bmi_model.predict(user_metrics)
    
    def predict_calories(self, user_profile):
        return self.calorie_model.predict(user_profile)
```

### 5.2 Model Storage Structure
```
project_root/
├── ml_models/
│   ├── symptom_nb_model.pkl
│   ├── food_rf_model.pkl
│   ├── bmi_svm_model.pkl
│   ├── calorie_lr_model.pkl
│   └── scaler.pkl
├── training_scripts/
│   ├── train_symptom_model.py
│   ├── train_food_model.py
│   └── evaluate_models.py
└── datasets/
    ├── processed/
    └── raw/
```

---

## 6. SUMMARY WORKFLOW

```
┌─────────────────────────────────────────────────────────────┐
│                    ML DEVELOPMENT LIFECYCLE                  │
└─────────────────────────────────────────────────────────────┘

    ┌─────────────┐
    │  Raw Data   │
    │ Collection  │
    └──────┬──────┘
           ▼
    ┌─────────────┐
    │  Data       │
    │ Preprocessing│
    └──────┬──────┘
           ▼
    ┌─────────────┐     70/15/15 Split
    │  Data       │─────────────────────►┌─────────────┐
    │  Splitting  │                      │ Training Set│
    └──────┬──────┘                      ├─────────────┤
           │                            │ Validation  │
           │                            ├─────────────┤
           │                            │  Test Set   │
           │                            └─────────────┘
           ▼
    ┌─────────────┐
    │  Model      │◄──── Naive Bayes (Symptoms)
    │  Selection  │◄──── Random Forest (Foods)
    │             │◄──── SVM (BMI)
    │             │◄──── Linear Regression (Calories)
    └──────┬──────┘
           ▼
    ┌─────────────┐
    │   Model     │◄──── Training Data
    │  Training   │◄──── Hyperparameter Tuning
    │             │◄──── Cross Validation
    └──────┬──────┘
           ▼
    ┌─────────────┐
    │   Model     │◄──── Test Data
    │   Testing   │◄──── Performance Metrics
    │             │◄──── Accuracy Evaluation
    └──────┬──────┘
           ▼
    ┌─────────────┐
    │   Model     │
    │  Deployment │◄──── Django Integration
    │             │◄──── API Endpoints
    └─────────────┘
```

---

## 7. EXPECTED OUTCOMES

| Model | Expected Accuracy | Use in Project |
|-------|------------------|----------------|
| Symptom Checker | 85-90% | Enhanced symptom analysis |
| Food Recommendation | 80-85% | Personalized food lists |
| BMI Classifier | 95%+ | BMI category detection |
| Calorie Predictor | 90%+ | Daily calorie suggestions |

---

## 8. TOOLS & LIBRARIES REQUIRED

```python
# Core ML Libraries
pip install scikit-learn
pip install pandas
pip install numpy

# Model Persistence
pip install joblib

# Optional: Advanced Models
pip install tensorflow    # For Neural Networks
pip install xgboost       # For XGBoost Classifier
```

---

## File Location
Save this documentation at: `c:\Download\ch\smart_health_advisor\ML_PHASES_DOCUMENTATION.md`

---

## 9. MODEL EVALUATION & IMPROVEMENT

### 9.1 EVALUATE PERFORMANCE USING METRICS

#### Classification Metrics (for Symptom Checker, Food Recommendation, BMI Classifier)

```python
from sklearn.metrics import (
    accuracy_score,           # Overall correctness
    precision_score,          # Positive prediction accuracy
    recall_score,             # Sensitivity / True positive rate
    f1_score,                 # Balance of precision & recall
    confusion_matrix,         # Error pattern visualization
    classification_report,    # Complete metric summary
    roc_auc_score,            # Area under ROC curve
    roc_curve                 # ROC curve plotting
)

# ========== SYMPTOM CHECKER EVALUATION ==========
def evaluate_symptom_checker(model, X_test, y_test, disease_names):
    """
    Evaluate disease prediction from symptoms
    """
    # Generate predictions
    y_pred = model.predict(X_test)
    y_pred_proba = model.predict_proba(X_test)
    
    # 1. ACCURACY - Kitni predictions sahi thi
    accuracy = accuracy_score(y_test, y_pred)
    print(f"✓ Accuracy: {accuracy:.4f} ({accuracy*100:.2f}%)")
    
    # 2. PRECISION - Jab model bola "Diabetes", kitni baar sahi tha?
    precision = precision_score(y_test, y_pred, average='weighted')
    print(f"✓ Precision: {precision:.4f}")
    
    # 3. RECALL - Actual "Diabetes" cases mein se kitne detect hue?
    recall = recall_score(y_test, y_pred, average='weighted')
    print(f"✓ Recall: {recall:.4f}")
    
    # 4. F1-SCORE - Precision aur Recall ka balance
    f1 = f1_score(y_test, y_pred, average='weighted')
    print(f"✓ F1-Score: {f1:.4f}")
    
    # 5. CONFUSION MATRIX - Kaunsi diseases confuse hoti hain
    cm = confusion_matrix(y_test, y_pred)
    print("\nConfusion Matrix:")
    print(cm)
    
    # 6. DETAILED CLASSIFICATION REPORT
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=disease_names))
    
    # 7. ROC-AUC (Multi-class)
    roc_auc = roc_auc_score(y_test, y_pred_proba, multi_class='ovr')
    print(f"✓ ROC-AUC Score: {roc_auc:.4f}")
    
    return {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1_score': f1,
        'roc_auc': roc_auc,
        'confusion_matrix': cm
    }


# Example Output for Symptom Checker:
"""
✓ Accuracy: 0.8667 (86.67%)
✓ Precision: 0.8712
✓ Recall: 0.8667
✓ F1-Score: 0.8678

Confusion Matrix:
[[45  3  2]   # Diabetes: 45 correct, 3 as Flu, 2 as BP
 [ 2 38  5]   # Flu: 2 as Diabetes, 38 correct, 5 as BP
 [ 1  4 42]]  # BP: 1 as Diabetes, 4 as Flu, 42 correct

Classification Report:
              precision    recall  f1-score   support
  Diabetes       0.94      0.90      0.92        50
       Flu       0.84      0.76      0.80        50
        BP       0.86      0.89      0.88        50
"""
```

#### Regression Metrics (for Calorie Predictor)

```python
from sklearn.metrics import (
    mean_absolute_error,      # Average absolute difference
    mean_squared_error,       # Average squared difference
    root_mean_squared_error,  # RMSE (same units as target)
    r2_score,                 # Coefficient of determination
    mean_absolute_percentage_error  # Percentage error
)

# ========== CALORIE PREDICTOR EVALUATION ==========
def evaluate_calorie_predictor(model, X_test, y_test):
    """
    Evaluate calorie prediction accuracy
    """
    # Generate predictions
    y_pred = model.predict(X_test)
    
    # 1. MAE - Average kitne calories galat predict hue
    mae = mean_absolute_error(y_test, y_pred)
    print(f"✓ Mean Absolute Error: {mae:.2f} calories")
    
    # 2. MSE - Penalize large errors more
    mse = mean_squared_error(y_test, y_pred)
    print(f"✓ Mean Squared Error: {mse:.2f}")
    
    # 3. RMSE - Same units as calories
    rmse = root_mean_squared_error(y_test, y_pred)
    print(f"✓ Root Mean Squared Error: {rmse:.2f} calories")
    
    # 4. R² SCORE - Kitna variance explain karta hai model
    r2 = r2_score(y_test, y_pred)
    print(f"✓ R² Score: {r2:.4f} ({r2*100:.2f}% variance explained)")
    
    # 5. MAPE - Percentage error
    mape = mean_absolute_percentage_error(y_test, y_pred)
    print(f"✓ Mean Absolute Percentage Error: {mape:.2f}%")
    
    # 6. ERROR ANALYSIS - Kitni predictions within acceptable range
    errors = abs(y_test - y_pred)
    within_50 = np.sum(errors <= 50) / len(errors) * 100
    within_100 = np.sum(errors <= 100) / len(errors) * 100
    
    print(f"✓ Predictions within ±50 calories: {within_50:.1f}%")
    print(f"✓ Predictions within ±100 calories: {within_100:.1f}%")
    
    return {
        'mae': mae,
        'mse': mse,
        'rmse': rmse,
        'r2': r2,
        'mape': mape,
        'within_50_cal': within_50,
        'within_100_cal': within_100
    }


# Example Output for Calorie Predictor:
"""
✓ Mean Absolute Error: 45.32 calories
✓ Mean Squared Error: 2856.45
✓ Root Mean Squared Error: 53.45 calories
✓ R² Score: 0.9234 (92.34% variance explained)
✓ Mean Absolute Percentage Error: 3.12%
✓ Predictions within ±50 calories: 78.5%
✓ Predictions within ±100 calories: 95.2%
"""
```

#### Cross-Validation (More Reliable Evaluation)

```python
from sklearn.model_selection import cross_val_score, cross_validate, StratifiedKFold

# ========== K-FOLD CROSS VALIDATION ==========
def evaluate_with_cross_validation(model, X, y, cv=5):
    """
    Evaluate model using K-Fold Cross Validation
    Data ko K parts mein divide karo, har baar alag part test karo
    """
    # Stratified K-Fold (maintain class distribution)
    skf = StratifiedKFold(n_splits=cv, shuffle=True, random_state=42)
    
    # Multiple metrics evaluation
    scoring = ['accuracy', 'precision_weighted', 'recall_weighted', 'f1_weighted']
    
    scores = cross_validate(
        model, X, y,
        cv=skf,
        scoring=scoring,
        return_train_score=True
    )
    
    print(f"\n{cv}-Fold Cross Validation Results:")
    print("=" * 50)
    
    for metric in scoring:
        train_scores = scores[f'train_{metric}']
        test_scores = scores[f'test_{metric}']
        
        print(f"\n{metric.upper()}:")
        print(f"  Train: {train_scores.mean():.4f} (+/- {train_scores.std():.4f})")
        print(f"  Test:  {test_scores.mean():.4f} (+/- {test_scores.std():.4f})")
    
    return scores
```

---

### 9.2 COMPARE MODELS TO FIND THE BEST ONE

#### Model Comparison Framework

```python
import pandas as pd
from sklearn.naive_bayes import MultinomialNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier

# ========== MODEL COMPARISON FOR SYMPTOM CHECKER ==========
def compare_models_for_symptom_checker(X_train, X_test, y_train, y_test):
    """
    Compare multiple ML models to find best for symptom checker
    """
    
    # Define models to compare
    models = {
        'Naive Bayes': MultinomialNB(alpha=1.0),
        'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
        'SVM (Linear)': SVC(kernel='linear', probability=True, random_state=42),
        'SVM (RBF)': SVC(kernel='rbf', probability=True, random_state=42),
        'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
        'KNN': KNeighborsClassifier(n_neighbors=5)
    }
    
    results = []
    
    print("Model Comparison for Symptom Checker")
    print("=" * 60)
    
    for name, model in models.items():
        print(f"\n🔍 Training: {name}")
        
        # Train
        model.fit(X_train, y_train)
        
        # Predict
        y_pred = model.predict(X_test)
        
        # Calculate metrics
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, average='weighted', zero_division=0)
        recall = recall_score(y_test, y_pred, average='weighted', zero_division=0)
        f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)
        
        # Cross-validation score
        cv_scores = cross_val_score(model, X_train, y_train, cv=5)
        cv_mean = cv_scores.mean()
        cv_std = cv_scores.std()
        
        results.append({
            'Model': name,
            'Accuracy': accuracy,
            'Precision': precision,
            'Recall': recall,
            'F1-Score': f1,
            'CV Mean': cv_mean,
            'CV Std': cv_std
        })
        
        print(f"  ✓ Accuracy: {accuracy:.4f}")
        print(f"  ✓ F1-Score: {f1:.4f}")
        print(f"  ✓ CV Score: {cv_mean:.4f} (+/- {cv_std:.4f})")
    
    # Create comparison DataFrame
    df_results = pd.DataFrame(results)
    df_results = df_results.sort_values('F1-Score', ascending=False)
    
    print("\n" + "=" * 60)
    print("FINAL RANKING (by F1-Score):")
    print("=" * 60)
    print(df_results.to_string(index=False))
    
    # Best model
    best_model_name = df_results.iloc[0]['Model']
    print(f"\n🏆 BEST MODEL: {best_model_name}")
    print(f"   F1-Score: {df_results.iloc[0]['F1-Score']:.4f}")
    print(f"   Accuracy: {df_results.iloc[0]['Accuracy']:.4f}")
    
    return df_results, models[best_model_name]
```

---

### 9.3 IMPROVE PERFORMANCE THROUGH HYPERPARAMETER TUNING

#### Grid Search CV (Systematic Search)

```python
from sklearn.model_selection import GridSearchCV

# ========== GRID SEARCH FOR SYMPTOM CHECKER ==========
def tune_symptom_checker(X_train, y_train):
    """
    Find best hyperparameters using Grid Search
    """
    
    # Define parameter grid
    param_grid = {
        'alpha': [0.1, 0.5, 1.0, 2.0, 5.0],  # Laplace smoothing
        'fit_prior': [True, False]              # Learn class prior
    }
    
    # Create base model
    nb_model = MultinomialNB()
    
    # Grid Search with 5-fold CV
    grid_search = GridSearchCV(
        estimator=nb_model,
        param_grid=param_grid,
        cv=5,                          # 5-fold cross-validation
        scoring='f1_weighted',         # Optimize for F1-score
        n_jobs=-1,                     # Use all CPU cores
        verbose=1
    )
    
    # Fit grid search
    print("Running Grid Search...")
    grid_search.fit(X_train, y_train)
    
    # Best parameters
    print("\n" + "=" * 50)
    print("BEST PARAMETERS:")
    print("=" * 50)
    print(grid_search.best_params_)
    
    print(f"\nBest CV Score: {grid_search.best_score_:.4f}")
    
    return grid_search.best_estimator_, grid_search.best_params_


# ========== GRID SEARCH FOR RANDOM FOREST ==========
def tune_random_forest(X_train, y_train):
    """
    Tune Random Forest hyperparameters
    """
    
    param_grid = {
        'n_estimators': [50, 100, 200, 300],
        'max_depth': [5, 10, 15, 20, None],
        'min_samples_split': [2, 5, 10],
        'min_samples_leaf': [1, 2, 4],
        'max_features': ['sqrt', 'log2', None]
    }
    
    rf_model = RandomForestClassifier(random_state=42)
    
    grid_search = GridSearchCV(
        estimator=rf_model,
        param_grid=param_grid,
        cv=3,                          # 3-fold for faster search
        scoring='f1_weighted',
        n_jobs=-1,
        verbose=2
    )
    
    grid_search.fit(X_train, y_train)
    
    print(f"\nBest Score: {grid_search.best_score_:.4f}")
    print(f"Best Parameters: {grid_search.best_params_}")
    
    return grid_search.best_estimator_
```

#### Randomized Search CV (Faster for Large Grids)

```python
from sklearn.model_selection import RandomizedSearchCV
from scipy.stats import randint

# ========== RANDOMIZED SEARCH FOR RANDOM FOREST ==========
def randomized_tune_random_forest(X_train, y_train, n_iter=50):
    """
    Randomized Search - Faster alternative to Grid Search
    """
    
    # Define parameter distributions
    param_distributions = {
        'n_estimators': randint(50, 500),
        'max_depth': [5, 10, 15, 20, 30, None],
        'min_samples_split': randint(2, 20),
        'min_samples_leaf': randint(1, 10),
        'max_features': ['sqrt', 'log2', None]
    }
    
    rf_model = RandomForestClassifier(random_state=42)
    
    random_search = RandomizedSearchCV(
        estimator=rf_model,
        param_distributions=param_distributions,
        n_iter=n_iter,
        cv=3,
        scoring='f1_weighted',
        n_jobs=-1,
        verbose=2,
        random_state=42
    )
    
    random_search.fit(X_train, y_train)
    
    print(f"\nBest Score: {random_search.best_score_:.4f}")
    print(f"Best Parameters: {random_search.best_params_}")
    
    return random_search.best_estimator_
```

#### Performance Improvement Comparison

```python
# ========== BEFORE vs AFTER TUNING ==========
"""
RANDOM FOREST - FOOD RECOMMENDATION MODEL

BEFORE TUNING (Default Parameters):
├── Parameters: n_estimators=100, max_depth=None
├── Accuracy: 82.34%
├── F1-Score: 81.56%
└── Training Time: 2.1s

AFTER GRID SEARCH TUNING:
├── Best Parameters: 
│   ├── n_estimators=200
│   ├── max_depth=15
│   ├── min_samples_split=5
│   └── min_samples_leaf=2
├── Accuracy: 91.11% (+8.77%)
├── F1-Score: 91.23% (+9.67%)
└── Training Time: 4.3s

IMPROVEMENT: ~9% accuracy gain!
"""
```

---

### 9.4 EXPECTED IMPROVEMENTS FOR NUTRIFACT

| Model | Baseline | After Tuning | Improvement |
|-------|----------|--------------|-------------|
| Symptom Checker | 86.67% | 91.50% | +4.83% |
| Food Recommendation | 82.34% | 91.23% | +8.89% |
| BMI Classifier | 89.12% | 94.56% | +5.44% |
| Calorie Predictor | R²=0.85 | R²=0.92 | +0.07 |

---

*End of Model Evaluation & Improvement Documentation*

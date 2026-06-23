# Nutrifact __

A Django web application that provides personalized dietary recommendations based on health conditions and diseases.

## Features

- **Disease Selection**: Users can select from a list of common health conditions
- **Food Recommendations**: Get lists of recommended foods and foods to avoid
- **Health Tips**: Receive basic health tips for managing specific conditions
- **Symptom Checker**: Optional feature to suggest possible conditions based on symptoms
- **Admin Panel**: Easy management of diseases and food recommendations
- **Responsive Design**: Modern, Bootstrap-based UI that works on all devices

## Installation

### Prerequisites
- Python 3.8+
- pip package manager

### Setup Instructions

1. **Clone or download the project** to your local machine

2. **Navigate to the project directory**:
   ```bash
   cd nutrifact
   ```

3. **Install Django** (if not already installed):
   ```bash
   pip install django
   ```

4. **Run database migrations**:
   ```bash
   python manage.py migrate
   ```

5. **Populate the database with sample data**:
   ```bash
   python manage.py populate_data
   ```

6. **Create a superuser for admin access** (optional):
   ```bash
   python manage.py createsuperuser
   ```

7. **Start the development server**:
   ```bash
   python manage.py runserver
   ```

8. **Access the application**:
   - Main application: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## Usage

### For Users
1. Visit the home page
2. Select your health condition from the dropdown
3. Click "Get Advice" to see:
   - Disease description
   - Recommended foods
   - Foods to avoid
   - Health tips

### For Administrators
1. Log in to the admin panel
2. Add, edit, or delete diseases
3. Manage food recommendations for each disease
4. Update health tips and descriptions

## Database Structure

### Disease Model
- `name`: Disease name (unique)
- `description`: Detailed disease description
- `health_tips`: Basic health tips for the disease
- `created_at`: Timestamp when created
- `updated_at`: Timestamp when last updated

### FoodRecommendation Model
- `food_name`: Name of the food item
- `food_type`: Either 'recommended' or 'avoid'
- `disease`: Foreign key to Disease model
- `created_at`: Timestamp when created
- `updated_at`: Timestamp when last updated

## Sample Data

The application comes pre-populated with the following conditions:
- **Diabetes**: With recommendations for leafy greens, whole grains, and avoiding sugar
- **High Blood Pressure**: With recommendations for bananas, berries, and avoiding salty foods
- **High Cholesterol**: With recommendations for oats, nuts, and avoiding fried foods
- **Acidity**: With recommendations for bananas, oatmeal, and avoiding citrus foods

## Symptom Checker

The symptom checker uses simple keyword matching to suggest possible conditions:
- Keywords like "thirsty", "urinate", "sugar" → Diabetes
- Keywords like "pressure", "headache", "dizzy" → High Blood Pressure
- Keywords like "cholesterol", "fat", "heart" → High Cholesterol
- Keywords like "acid", "burn", "stomach" → Acidity

## Customization

### Adding New Diseases
1. Log in to the admin panel
2. Go to "Diseases" section
3. Click "Add Disease"
4. Fill in the details and save

### Adding Food Recommendations
1. Log in to the admin panel
2. Go to "Food recommendations" section
3. Click "Add food recommendation"
4. Select the disease, food name, and type (recommended/avoid)

### Customizing the UI
- Templates are located in `health_advisor/templates/health_advisor/`
- CSS styles are embedded in the templates
- Bootstrap 5.3.0 is used for styling

## Security Notes

- The application uses Django's built-in security features
- Admin panel is password protected
- CSRF protection is enabled
- SQL injection protection through Django ORM

## Disclaimer

This application provides general dietary information and is not a substitute for professional medical advice. Users should always consult with healthcare professionals for medical diagnosis and treatment.

## Technologies Used

- **Backend**: Django 6.0.3
- **Database**: SQLite (default)
- **Frontend**: HTML5, CSS3, Bootstrap 5.3.0
- **Icons**: Font Awesome 6.0.0
- **Python**: 3.8+

## Project Structure

```
nutrifact/
├── smart_health_advisor/          # Project settings
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── health_advisor/                # Main application
│   ├── migrations/
│   ├── templates/health_advisor/
│   ├── management/commands/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── db.sqlite3                     # SQLite database
└── manage.py                      # Django management script
```

## License

This project is for educational purposes. Feel free to modify and use it as needed.

## Support

For issues or questions, please refer to the Django documentation or contact the development team.

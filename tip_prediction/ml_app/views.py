import joblib
import os
from pathlib import Path
from django.shortcuts import render
from django.conf import settings
from sklearn.preprocessing import LabelEncoder
from .forms import TipPredictionForm
from .models import Prediction
from django.contrib import messages

# Get the absolute path to the model file
BASE_PATH = Path(__file__).resolve().parent.parent.parent
MODEL_PATH = BASE_PATH / 'ml_model' / 'models' / 'xgb_model.pkl'

def home(request):
    prediction_result = None
    encoded_features = None
    
    if request.method == 'POST':
        form = TipPredictionForm(request.POST)
        if form.is_valid():
            try:
                # Get form data and print for debugging
                total_bill = form.cleaned_data['total_bill']
                sex = form.cleaned_data['sex']
                smoker = form.cleaned_data['smoker']
                day = form.cleaned_data['day']
                time = form.cleaned_data['time']
                size = form.cleaned_data['size']
                
                print(f"Form Data: bill={total_bill}, sex={sex}, smoker={smoker}, day={day}, time={time}, size={size}")
                
                # Encode categorical variables exactly as in the notebook
                sex_le = LabelEncoder()
                sex_le.fit(['Female', 'Male'])  # Order matters, match notebook
                sex_encoded = sex_le.transform([sex])[0]
                
                smoker_le = LabelEncoder()
                smoker_le.fit(['No', 'Yes'])  # Order matters, match notebook
                smoker_encoded = smoker_le.transform([smoker])[0]
                
                day_le = LabelEncoder()
                day_le.fit(['Thur', 'Fri', 'Sat', 'Sun'])  # Order matters
                day_encoded = day_le.transform([day])[0]
                
                time_le = LabelEncoder()
                time_le.fit(['Lunch', 'Dinner'])  # Order matters
                time_encoded = time_le.transform([time])[0]
                
                # Create feature array in the same order as training
                features = [[total_bill, sex_encoded, smoker_encoded, 
                           day_encoded, time_encoded, size]]
                
                # Load model and make prediction
                print(f"Looking for model at: {MODEL_PATH}")
                print(f"File exists: {MODEL_PATH.exists()}")
                
                try:
                    model = joblib.load(str(MODEL_PATH))
                    print("Model loaded successfully")
                    print(f"Feature array shape: {len(features)}x{len(features[0])}")
                    prediction = model.predict(features)[0]
                    print(f"Prediction made: {prediction}")
                except Exception as e:
                    print(f"Error during model operations: {str(e)}")
                    raise
                
                # Save prediction to database
                try:
                    Prediction.objects.create(
                        total_bill=total_bill,
                        sex=sex,
                        smoker=smoker,
                        day=day,
                        time=time,
                        size=size,
                        predicted_tip=round(prediction, 2)
                    )
                except Exception as db_error:
                    print(f"Database error: {str(db_error)}")
                    # Continue even if database save fails
                    pass
                
                prediction_result = round(prediction, 2)
                encoded_features = {
                    'Total Bill': total_bill,
                    'Sex (encoded)': sex_encoded,
                    'Smoker (encoded)': smoker_encoded,
                    'Day (encoded)': day_encoded,
                    'Time (encoded)': time_encoded,
                    'Party Size': size
                }
            except FileNotFoundError as e:
                messages.error(request, f"Error: {str(e)}")
            except Exception as e:
                messages.error(request, f"Error making prediction: {str(e)}")
    else:
        form = TipPredictionForm()
    
    return render(request, 'ml_app/home.html', {
        'form': form,
        'prediction': prediction_result,
        'encoded_features': encoded_features
    })

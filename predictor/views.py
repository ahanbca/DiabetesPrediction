import os
import numpy as np
import joblib
from django.shortcuts import render
from django.conf import settings
from .forms import DiabetesForm

# Load scaler and model together
MODEL_PATH = os.path.join(settings.BASE_DIR, 'diabetes_model.pkl')
scaler, model = joblib.load(MODEL_PATH)

# Helper: expected feature order
FEATURE_ORDER = [
    'pregnancies', 'glucose', 'bloodpressure', 'skinthickness',
    'insulin', 'bmi', 'dpf', 'age'
]

def predict_view(request):
    result = None
    error = None
    if request.method == 'POST':
        form = DiabetesForm(request.POST)
        if form.is_valid():
            # prepare features in the expected order
            features = [form.cleaned_data[f] for f in FEATURE_ORDER]
            X = np.array([features])  # shape (1, 8)

            try:
                # Scale features before prediction
                X_scaled = scaler.transform(X)

                # Predict
                pred = model.predict(X_scaled)
                pred_label = int(pred[0])

                prob = None
                if hasattr(model, "predict_proba"):
                    proba = model.predict_proba(X_scaled)[0]
                    prob = float(proba.max())

                # Correct interpretation of labels
                result = {
                    'prediction': pred_label,
                    'probability': prob,
                    'message': 'Not Diabetic' if pred_label == 0 else 'Diabetic'
                }
            except Exception as e:
                error = str(e)
    else:
        form = DiabetesForm()

    return render(request, 'predictor/home.html', {
        'form': form,
        'result': result,
        'error': error
    })

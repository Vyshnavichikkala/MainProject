from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
import json
from .models import Symptom, Prediction
from .ml_model.predictor import predict_symptoms

def index(request):
    """
    Renders the main page of the application, providing a list of all available symptoms
    to the template.
    """
    symptoms = Symptom.objects.all().order_by('name')
    context = {
        'symptoms': symptoms
    }
    return render(request, 'app_prediction/index.html', context)

@login_required
def predict_disease(request):
    """
    Handles the AJAX request for disease prediction for logged-in users.
    Saves the prediction to the user's history.
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            symptom_names = data.get('symptoms', [])

            if not symptom_names:
                return JsonResponse({'error': 'No symptoms provided.'}, status=400)

            # Get predictions from the simulated model
            predictions = predict_symptoms(symptom_names)

            # Save the prediction to the database, linked to the current user
            Prediction.objects.create(
                user=request.user,
                input_symptoms={'symptoms': symptom_names},
                prediction_result={'predictions': predictions}
            )

            return JsonResponse({'predictions': predictions})
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON.'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    return JsonResponse({'error': 'Invalid request method.'}, status=405)

@login_required
def history_view(request):
    """
    Displays the prediction history for the currently logged-in user.
    """
    predictions = Prediction.objects.filter(user=request.user).order_by('-created_at')
    context = {
        'predictions': predictions
    }
    return render(request, 'app_prediction/history.html', context)
# server.py - Ham/Spam Classification API
import pandas as pd
from fastapi import FastAPI
import numpy as np
import pickle
import os

# Define model location
model_path = 'app/ham_spam_classifier_pipeline.pkl'

# Load the trained pipeline
try:
    with open(model_path, 'rb') as model_file:
        classification_pipeline = pickle.load(model_file)
    print(f"Model loaded successfully from {model_path}")
except Exception as e:
    print(f"Error loading model: {e}")
    # Provide a fallback for development/testing
    classification_pipeline = None

# Define classification labels
message_categories = np.array(['Ham', 'Spam'])

# Initialize API service
api_service = FastAPI(
    title="Ham/Spam Classification API",
    description="API for classifying messages as ham or spam",
    version="1.1.0"
)

@api_service.get('/')
def service_status():
    """Returns API status information"""
    return {
        'status': 'operational',
        'service': 'Ham/Spam Classification API',
        'model_loaded': classification_pipeline is not None
    }

@api_service.post('/predict')
def classify_message(data: dict) -> str:
    """
    Determines if a message is ham or spam.

    Args:
        data (dict): A dictionary containing the message to analyze.
                     Format: {"email": "Message content here"}

    Returns:
        str: Classification result - either 'Ham' or 'Spam'
    """        
    if classification_pipeline is None:
        return "Error: Model not loaded"
    
    # Process message using the pipeline
    classification_result = classification_pipeline.predict(pd.Series(data['email']))
    
    # Return human-readable category
    message_category = message_categories[classification_result][0]
    return message_category

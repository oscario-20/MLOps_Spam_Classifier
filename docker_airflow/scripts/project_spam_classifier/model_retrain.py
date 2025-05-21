import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import pickle
import os


def update_ham_spam_model():
    # Define training data location
    training_data_path = '/opt/airflow/scripts/project_spam_classifier/dataset/training_data.csv'
    dataset = pd.read_csv(training_data_path)

    # Initialize text processing component
    text_processor = CountVectorizer()
    
    # Initialize classification algorithm
    classifier_algorithm = MultinomialNB()

    # Assemble processing and classification pipeline
    model_pipeline = Pipeline([
        ('text_processor', text_processor),
        ('classifier_algorithm', classifier_algorithm)
    ])

    # Train the pipeline on message data
    model_pipeline.fit(dataset['email'], dataset['spam'])

    # Define model storage location
    model_directory = '/opt/airflow/spam_backend/app'
    model_filename = 'ham_spam_classifier_pipeline.pkl'
    model_path = os.path.join(model_directory, model_filename)

    # Ensure storage directory exists
    if not os.path.exists(model_directory):
        os.makedirs(model_directory)

    # Persist trained model to disk
    with open(model_path, 'wb') as model_file:
        pickle.dump(model_pipeline, model_file)
    
    print(f"Updated model saved to {model_path}")

if __name__ == "__main__":
    update_ham_spam_model()
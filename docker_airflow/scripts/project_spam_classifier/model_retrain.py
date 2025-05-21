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

    # Commented legacy code preserved for reference
    # relative_path = '../../../storage/spam_classifier_pipeline.pkl'
    # script_dir = os.path.dirname(__file__)
    # file_path = os.path.join(script_dir, relative_path)
    # with open(file_path, 'wb') as file:
    #     pickle.dump(pipeline, file)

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



# import pandas as pd
# from sklearn.pipeline import Pipeline
# from sklearn.feature_extraction.text import CountVectorizer
# from sklearn.naive_bayes import MultinomialNB
# import pickle
# import os


# def retrain_model():
#     # script_dir = os.path.dirname(__file__)
#     file_path = '/opt/airflow/scripts/project_spam_classifier/dataset/training_data.csv'
#     df = pd.read_csv(file_path)

#     vectorizer = CountVectorizer()
#     naive_bayes_classifier = MultinomialNB()

#     # Creating a pipeline for the whole process
#     pipeline = Pipeline([
#         ('vectorizer', vectorizer),
#         ('classifier', naive_bayes_classifier)
#     ])

#     pipeline.fit(df['email'], df['spam'])

#     # relative_path = '../../../storage/spam_classifier_pipeline.pkl'

#     # script_dir = os.path.dirname(__file__)
#     # file_path = os.path.join(script_dir, relative_path)
    
#     # with open(file_path, 'wb') as file:
#     #     pickle.dump(pipeline, file)

#     output_dir = '/opt/airflow/spam_backend/app'
#     output_file = 'spam_classifier_pipeline.pkl'
#     file_path = os.path.join(output_dir, output_file)

#     # Create the directory if it does not exist
#     if not os.path.exists(output_dir):
#         os.makedirs(output_dir)

#     # Save the pipeline to the specified path
#     with open(file_path, 'wb') as file:
#         pickle.dump(pipeline, file)

# if __name__ == "__main__":
#     retrain_model()



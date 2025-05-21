import pandas as pd
import numpy as np
import os
from scipy.stats import ks_2samp

def evaluate_data_drift():
    # Locate the script directory
    base_dir = os.path.dirname(os.path.abspath(__file__))

    # Build path to the data directory
    data_location = os.path.join(base_dir, 'dataset')

    # Establish full paths to comparison datasets
    baseline_data_path = os.path.join(data_location, 'reference.csv')
    current_data_path = os.path.join(data_location, 'valid_disturbed.csv')

    # Import datasets for comparison
    baseline = pd.read_csv(baseline_data_path)
    current = pd.read_csv(current_data_path)
    
    print(f"Baseline dataset dimensions: {baseline.shape}")
    print(f"Current dataset dimensions: {current.shape}")
    
    # Implement comprehensive drift evaluation methodology
    # 1. Examine ham/spam distribution changes
    drift_found = False
    
    # Analyze shifts in ham/spam proportions
    baseline_ham_spam_ratio = baseline['spam'].mean()
    current_ham_spam_ratio = current['spam'].mean()
    ratio_deviation = abs(baseline_ham_spam_ratio - current_ham_spam_ratio)
    
    print(f"Baseline ham/spam ratio: {baseline_ham_spam_ratio:.4f}")
    print(f"Current ham/spam ratio: {current_ham_spam_ratio:.4f}")
    print(f"Absolute deviation: {ratio_deviation:.4f}")
    
    # Flag significant distribution shifts (threshold: 5%)
    if ratio_deviation > 0.05:
        print("Distribution shift detected in ham/spam proportions")
        drift_found = True
    
    # 2. Apply Kolmogorov-Smirnov test to assess prediction distribution changes
    if 'predict_proba' in baseline.columns and 'predict_proba' in current.columns:
        statistic, significance = ks_2samp(baseline['predict_proba'], current['predict_proba'])
        print(f"KS analysis results - statistic: {statistic:.4f}, significance: {significance:.4f}")
        
        # Statistical significance threshold of 0.05
        if significance < 0.05:
            print("Significant shift detected in prediction distributions")
            drift_found = True
    
    # 3. Text characteristic analysis - message length comparison
    if 'email' in baseline.columns and 'email' in current.columns:
        baseline_message_length = baseline['email'].str.len().mean()
        current_message_length = current['email'].str.len().mean()
        length_deviation_percent = abs(baseline_message_length - current_message_length) / baseline_message_length
        
        print(f"Baseline average message length: {baseline_message_length:.2f}")
        print(f"Current average message length: {current_message_length:.2f}")
        print(f"Percent change: {length_deviation_percent:.2%}")
        
        # Flag significant text length changes (threshold: 20%)
        if length_deviation_percent > 0.2:
            print("Notable change detected in message characteristics")
            drift_found = True
    
    # 4. Summarize findings
    print(f"Drift evaluation conclusion: {drift_found}")
    
    # Return standardized result for Airflow pipeline
    return "True" if drift_found else "False"

if __name__ == "__main__":
    evaluation_result = evaluate_data_drift()
    print(evaluation_result)  # Output for Airflow XCom


# import pandas as pd
# import numpy as np
# import os
# from scipy.stats import ks_2samp

# def check_drift():
#     # Get the directory of the current script
#     script_dir = os.path.dirname(os.path.abspath(__file__))

#     # Construct the path to the 'dataset' folder
#     dataset_dir = os.path.join(script_dir, 'dataset')

#     # Construct the full paths to the CSV files
#     reference_path = os.path.join(dataset_dir, 'reference.csv')
#     valid_disturbed_path = os.path.join(dataset_dir, 'valid_disturbed.csv')

#     # Read the CSV files using the full paths
#     reference = pd.read_csv(reference_path)
#     valid_disturbed = pd.read_csv(valid_disturbed_path)
    
#     print(f"Reference data shape: {reference.shape}")
#     print(f"Current data shape: {valid_disturbed.shape}")
    
#     # Create our own drift detection logic
#     # 1. Check distribution of target variable
#     drift_detected = False
    
#     # Check if the distribution of spam/ham has changed
#     ref_spam_ratio = reference['spam'].mean()
#     current_spam_ratio = valid_disturbed['spam'].mean()
#     spam_diff = abs(ref_spam_ratio - current_spam_ratio)
    
#     print(f"Reference spam ratio: {ref_spam_ratio:.4f}")
#     print(f"Current spam ratio: {current_spam_ratio:.4f}")
#     print(f"Difference: {spam_diff:.4f}")
    
#     # If spam ratio has changed by more than 5%, consider it drift
#     if spam_diff > 0.05:
#         print("Drift detected in target distribution")
#         drift_detected = True
    
#     # 2. Check distribution of prediction probabilities using KS test
#     if 'predict_proba' in reference.columns and 'predict_proba' in valid_disturbed.columns:
#         ks_stat, p_value = ks_2samp(reference['predict_proba'], valid_disturbed['predict_proba'])
#         print(f"KS test on predictions - statistic: {ks_stat:.4f}, p-value: {p_value:.4f}")
        
#         # If p-value is less than 0.05, distributions are significantly different
#         if p_value < 0.05:
#             print("Drift detected in prediction distribution")
#             drift_detected = True
    
#     # 3. Basic text feature analysis - compare average text length
#     if 'email' in reference.columns and 'email' in valid_disturbed.columns:
#         ref_text_length = reference['email'].str.len().mean()
#         current_text_length = valid_disturbed['email'].str.len().mean()
#         length_diff_pct = abs(ref_text_length - current_text_length) / ref_text_length
        
#         print(f"Reference avg text length: {ref_text_length:.2f}")
#         print(f"Current avg text length: {current_text_length:.2f}")
#         print(f"Difference (%): {length_diff_pct:.2%}")
        
#         # If text length has changed by more than 20%, consider it drift
#         if length_diff_pct > 0.2:
#             print("Drift detected in text features")
#             drift_detected = True
    
#     # 4. Print overall result
#     print(f"Overall drift detected: {drift_detected}")
    
#     # Return result for Airflow
#     return "True" if drift_detected else "False"

# if __name__ == "__main__":
#     result = check_drift()
#     print(result)  # Print the result for Airflow to capture


# from evidently.metrics import TextDescriptorsDriftMetric, ColumnDriftMetric
# from evidently.pipeline.column_mapping import ColumnMapping
# from evidently.report import Report
# import json
# import pandas as pd
# import os

# def check_drift():
# # Get the directory of the current script
#     script_dir = os.path.dirname(os.path.abspath(__file__))

#     # Construct the path to the 'dataset' folder
#     dataset_dir = os.path.join(script_dir, 'dataset')

#     # Construct the full paths to the CSV files
#     reference_path = os.path.join(dataset_dir, 'reference.csv')
#     valid_disturbed_path = os.path.join(dataset_dir, 'valid_disturbed.csv')

#     # Read the CSV files using the full paths
#     reference = pd.read_csv(reference_path)
#     valid_disturbed = pd.read_csv(valid_disturbed_path)

#     # set up column mapping
#     column_mapping = ColumnMapping()

#     column_mapping.target = 'spam'
#     column_mapping.prediction = 'predict_proba'
#     column_mapping.text_features = ['email']

#     # list features so text field is not treated as a regular feature
#     column_mapping.numerical_features = []
#     column_mapping.categorical_features = []

#     data_drift_report = Report(
#     metrics=[
#         ColumnDriftMetric('spam'),
#         ColumnDriftMetric('predict_proba'),
#         TextDescriptorsDriftMetric(column_name='email'),
#     ]
#     )
#     data_drift_report.run(reference_data=reference,
#                         current_data=valid_disturbed,
#                         column_mapping=column_mapping)
    
   
#     report_json = json.loads(data_drift_report.json())
#     dataset_drift_check = report_json['metrics'][2]['result']['dataset_drift']

#     print(dataset_drift_check)
#     return dataset_drift_check

# if __name__ == "__main__":
#     check_drift()

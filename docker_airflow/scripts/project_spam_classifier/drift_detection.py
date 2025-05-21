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
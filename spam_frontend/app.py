# import streamlit as st
# import json
# import requests
# url= "http://backend.docker:8000/predict"
# header = {'Content-Type': 'application/json'}

# st.set_page_config(page_title="Spam Classifier Front End")
# st.title("Welcome to the Spam Classifier Dashboard")
# st.write("Enter the Email you want to Predict")

# email = st.text_input("Email to predict")

# if st.button('Spam Classifier Prediction'):
#     data = {"email": email}
#     payload=json.dumps(data)
#     response = requests.request("POST", url, headers=header, data=payload)
#     response = response.text    
#     st.write(f"The Email is {str(response)}")

import streamlit as st
import json
import requests
url = "http://backend.docker:8000/predict"
header = {'Content-Type': 'application/json'}

# Custom page configuration with theme
st.set_page_config(
    page_title="Spam Detection Portal",
    page_icon="📧",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Add custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1E88E5;
        text-align: center;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #424242;
        margin-bottom: 2rem;
        text-align: center;
    }
    .prediction-box {
        padding: 1.5rem;
        border-radius: 0.7rem;
        margin-top: 1.5rem;
    }
    .spam-result {
        font-size: 1.3rem;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Header with custom styling
st.markdown('<p class="main-header">Email Filtering Assistant</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Paste the message you\'d like to analyze</p>', unsafe_allow_html=True)

# Add a separator
st.markdown("---")

# Container for input
with st.container():
    email = st.text_area("Email content", height=150)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        predict_button = st.button('Analyze Email', use_container_width=True)

# Show prediction in a formatted box
if predict_button and email:
    # Display a spinner while waiting for the result
    with st.spinner('Analyzing your message...'):
        data = {"email": email}
        payload = json.dumps(data)
        response = requests.request("POST", url, headers=header, data=payload)
        result = response.text
    
    # Different styling based on result
    if result == "Spam":
        box_color = "#FFCDD2"  # Light red for spam
        emoji = "⚠️"
    else:
        box_color = "#C8E6C9"  # Light green for ham
        emoji = "✅"
    
    st.markdown(f"""
    <div class="prediction-box" style="background-color: {box_color};">
        <p class="spam-result">{emoji} Classification Result: <span style="color: {'#D32F2F' if result == 'Spam' else '#2E7D32'};">{result}</span></p>
        <p>This email has been classified as shown above.</p>
    </div>
    """, unsafe_allow_html=True)

# Add a footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #757575; font-size: 0.8rem;">
    Email Spam Detection System
</div>
""", unsafe_allow_html=True)
import streamlit as st
import json
import requests

# API endpoint configuration
service_url = "http://backend.docker:8000/predict"
request_headers = {'Content-Type': 'application/json'}

# Custom page configuration with theme
st.set_page_config(
    page_title="Ham/Spam Analysis Portal",
    page_icon="📨",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Enhanced styling with custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.6rem;
        color: #3F51B5;
        text-align: center;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    .sub-header {
        font-size: 1.3rem;
        color: #555555;
        margin-bottom: 2.2rem;
        text-align: center;
        font-style: italic;
    }
    .prediction-box {
        padding: 1.8rem;
        border-radius: 0.8rem;
        margin-top: 2rem;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    }
    .classification-result {
        font-size: 1.5rem;
        font-weight: bold;
        letter-spacing: 0.5px;
    }
    .button-style {
        background-color: #3F51B5;
        color: white;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Application header with custom styling
st.markdown('<p class="main-header">Message Classification System</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Enter your message below for ham/spam analysis</p>', unsafe_allow_html=True)

# Visual separator
st.markdown("---")

# Input container
with st.container():
    message_text = st.text_area("Message content", height=180, 
                            placeholder="Paste your email or message here...")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        analyze_button = st.button('Classify Message', use_container_width=True)

# Process and display classification results
if analyze_button and message_text:
    # Show processing indicator
    with st.spinner('Processing your message...'):
        request_payload = json.dumps({"email": message_text})
        api_response = requests.request("POST", service_url, headers=request_headers, data=request_payload)
        classification = api_response.text
    
    # Style based on classification outcome
    if classification == "Spam":
        result_color = "#FBE9E7"  # Softer red for spam
        result_icon = "🚫"
        text_color = "#C62828"
    else:
        result_color = "#E8F5E9"  # Softer green for ham
        result_icon = "✓"
        text_color = "#2E7D32"
    
    # Display formatted result
    st.markdown(f"""
    <div class="prediction-box" style="background-color: {result_color};">
        <p class="classification-result">{result_icon} Classification: <span style="color: {text_color};">{classification}</span></p>
        <p>Our system has analyzed this message and determined the classification shown above.</p>
        <p style="font-size: 0.9rem; margin-top: 10px;">Confidence metrics are available in the backend logs.</p>
    </div>
    """, unsafe_allow_html=True)

# Application footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #78909C; font-size: 0.9rem;">
    Ham/Spam Classification System | Advanced Machine Learning
</div>
""", unsafe_allow_html=True)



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

# import streamlit as st
# import json
# import requests
# url = "http://backend.docker:8000/predict"
# header = {'Content-Type': 'application/json'}

# # Custom page configuration with theme
# st.set_page_config(
#     page_title="Spam Detection Portal",
#     page_icon="📧",
#     layout="centered",
#     initial_sidebar_state="collapsed"
# )

# # Add custom CSS
# st.markdown("""
# <style>
#     .main-header {
#         font-size: 2.5rem;
#         color: #1E88E5;
#         text-align: center;
#     }
#     .sub-header {
#         font-size: 1.2rem;
#         color: #424242;
#         margin-bottom: 2rem;
#         text-align: center;
#     }
#     .prediction-box {
#         padding: 1.5rem;
#         border-radius: 0.7rem;
#         margin-top: 1.5rem;
#     }
#     .spam-result {
#         font-size: 1.3rem;
#         font-weight: bold;
#     }
# </style>
# """, unsafe_allow_html=True)

# # Header with custom styling
# st.markdown('<p class="main-header">Email Filtering Assistant</p>', unsafe_allow_html=True)
# st.markdown('<p class="sub-header">Paste the message you\'d like to analyze</p>', unsafe_allow_html=True)

# # Add a separator
# st.markdown("---")

# # Container for input
# with st.container():
#     email = st.text_area("Email content", height=150)
    
#     col1, col2, col3 = st.columns([1, 2, 1])
#     with col2:
#         predict_button = st.button('Analyze Email', use_container_width=True)

# # Show prediction in a formatted box
# if predict_button and email:
#     # Display a spinner while waiting for the result
#     with st.spinner('Analyzing your message...'):
#         data = {"email": email}
#         payload = json.dumps(data)
#         response = requests.request("POST", url, headers=header, data=payload)
#         result = response.text
    
#     # Different styling based on result
#     if result == "Spam":
#         box_color = "#FFCDD2"  # Light red for spam
#         emoji = "⚠️"
#     else:
#         box_color = "#C8E6C9"  # Light green for ham
#         emoji = "✅"
    
#     st.markdown(f"""
#     <div class="prediction-box" style="background-color: {box_color};">
#         <p class="spam-result">{emoji} Classification Result: <span style="color: {'#D32F2F' if result == 'Spam' else '#2E7D32'};">{result}</span></p>
#         <p>This email has been classified as shown above.</p>
#     </div>
#     """, unsafe_allow_html=True)

# # Add a footer
# st.markdown("---")
# st.markdown("""
# <div style="text-align: center; color: #757575; font-size: 0.8rem;">
#     Email Spam Detection System
# </div>
# """, unsafe_allow_html=True)
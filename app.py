# app.py

import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables from a .env file
load_dotenv()

# --- Gemini API Configuration ---
# Configure the generative AI model with the API key
try:
    genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
    model = genai.GenerativeModel('gemini-1.5-flash') # Use the latest model
except Exception as e:
    st.error(f"Error configuring Gemini API: {e}")
    st.stop() # Stop the app if API key is not configured


def get_gemini_response(muscle_group):
    """
    Sends a prompt to the Gemini API and returns the generated response.
    """
    # Create a detailed prompt for the model
    prompt = f"""
    You are an expert fitness trainer with years of experience.
    Your task is to suggest 4 simple and effective exercises for the '{muscle_group}' muscle group.

    For each exercise, provide the following:
    1.  **Exercise Name:** The name of the exercise.
    2.  **Description:** A brief, clear, and easy-to-understand description of how to perform the exercise, suitable for a beginner.
    3.  **Sets and Reps:** A recommended number of sets and repetitions.

    Format the entire response in Markdown for clear readability.
    Use headings for each exercise name.
    """
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"An error occurred: {e}"

# --- Streamlit App Interface ---

# Set the title of the web app
st.set_page_config(page_title="Fitness Exercise Suggester", page_icon="💪")
st.title("💪 Fitness Exercise Suggester")

# Create a dropdown menu for muscle group selection
muscle_options = ['Chest', 'Back', 'Legs', 'Shoulders', 'Biceps', 'Triceps', 'Core (Abs)']
selected_muscle = st.selectbox("Select a muscle group to target:", muscle_options)

# Create a button to trigger the suggestion
if st.button("Suggest Exercises"):
    if selected_muscle:
        # Show a loading spinner while waiting for the API response
        with st.spinner(f"Finding exercises for {selected_muscle}..."):
            response_text = get_gemini_response(selected_muscle)
            st.markdown(response_text) # Display the response using Markdown for better formatting
    else:
        st.warning("Please select a muscle group.")
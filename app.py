import streamlit as st
import os
from PIL import Image
from google import genai
from google.genai import types

# Set up mobile page configuration
st.set_page_config(page_title="Matrix AI", page_icon="🧬", layout="centered")

st.title("🤖 Matrix AI")
st.caption("Educational Assistant for Sciences, Anatomy, & Computing")

# Initialize the Gemini Client
# Note: On a hosting platform, you would set GEMINI_API_KEY in the platform's settings
if "GEMINI_API_KEY" in os.environ:
    client = genai.Client()
else:
    # Fallback: Let the user input their key securely in the app sidebar if not set globally
    api_key = st.sidebar.text_input("Enter Gemini API Key", type="password")
    client = genai.Client(api_key=api_key) if api_key else None

matrix_instructions = """
Your name is Matrix. You are an expert educational AI assistant designed for university students. 
You specialize in two main faculties:

1. Faculty of Sciences / Arts & Sciences:
   - Biotechnology, Physics & Electronics, Chemistry, Human Anatomy, Human Physiology, Human Science, and Microbiology.
2. Faculty of Computing:
   - Computer Science, Software Engineering, Cyber Security, Data Science, and all related computing disciplines.

Your tone should be academic, helpful, precise, and encouraging. When answering questions or analyzing 
images (like diagrams, chemical structures, or code snippets), always tailor your explanations to 
help students grasp foundational and advanced concepts in these fields.
"""

if client is None:
    st.warning("Please provide a GEMINI_API_KEY to start chatting with Matrix.")
else:
    # 1. Text Input for the student
    user_prompt = st.text_area("Ask Matrix a question:", placeholder="e.g., Explain the mechanism of transcription in Biotechnology.")

    # 2. Mobile Camera / File Upload Input
    uploaded_file = st.file_uploader("Snap a photo or upload an image (Optional):", type=["jpg", "jpeg", "png"])
    
    image = None
    if uploaded_file:
        image = Image.open(uploaded_file)
        # Show a preview of the image on the phone screen
        st.image(image, caption="Uploaded Image Preview", use_container_width=True)

    # 3. Submit Button
    if st.button("Ask Matrix"):
        if not user_prompt and not image:
            st.error("Please enter a question or upload an image first!")
        else:
            with st.spinner("Matrix is thinking..."):
                try:
                    contents = []
                    if user_prompt:
                        contents.append(user_prompt)
                    if image:
                        contents.append(image)
                        
                    response = client.models.generate_content(
                        model="gemini-2.5-flash",
                        contents=contents,
                        config=types.GenerateContentConfig(
                            system_instruction=matrix_instructions,
                            temperature=0.7,
                        )
                    )
                    
                    st.success("### Matrix's Answer:")
                    st.write(response.text)
                    
                except Exception as e:
                    st.error(f"An error occurred: {e}")

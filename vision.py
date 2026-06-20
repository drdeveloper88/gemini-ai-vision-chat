"""
Streamlit UI for Gemini Vision & Chat Application
Provides an intuitive interface for image analysis and text chatting using Google Gemini.
"""

import streamlit as st
from PIL import Image
from dotenv import load_dotenv
from gemini_vision import GeminiVisionClient

# Load environment variables
load_dotenv()

# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Initialize Gemini client
@st.cache_resource
def get_gemini_client():
    return GeminiVisionClient()

try:
    gemini = get_gemini_client()
except ValueError as e:
    st.error(f"Configuration Error: {str(e)}")
    st.stop()

# Page config
st.set_page_config(
    page_title="Gemini Vision & Chat",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        color: #1f77e4;
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        color: #666;
        font-size: 1rem;
        margin-bottom: 1.5rem;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar for navigation
st.sidebar.markdown("# 🎯 Navigation")
app_mode = st.sidebar.radio(
    "Choose a feature:",
    ["🖼️ Image Analysis", "💬 Text Chat", "🎨 Combined Analysis"],
    index=0
)

st.sidebar.markdown("---")
st.sidebar.markdown("### About")
st.sidebar.info(
    "This app uses Google Gemini AI for:\n"
    "- **Image Analysis**: Describe and analyze images\n"
    "- **Text Chat**: Chat like ChatGPT\n"
    "- **Combined**: Analyze images with text context"
)

# ============================================================
# TAB 1: IMAGE ANALYSIS
# ============================================================
if app_mode == "🖼️ Image Analysis":
    st.markdown('<div class="main-header">🖼️ Image Analysis</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Upload an image and ask Gemini about it</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Upload Image")
        uploaded_file = st.file_uploader(
            "Choose an image...",
            type=["jpg", "jpeg", "png", "gif", "webp"],
            help="Supported formats: JPG, JPEG, PNG, GIF, WebP"
        )
        
        if uploaded_file is not None:
            image = Image.open(uploaded_file)
            st.image(image, caption="Uploaded Image", use_column_width=True)
    
    with col2:
        st.subheader("Ask Gemini")
        
        if uploaded_file is not None:
            # Option 1: Auto-describe
            if st.button("📝 Describe Image Automatically", use_container_width=True):
                with st.spinner("Analyzing image..."):
                    response = gemini.analyze_image_only(image)
                st.success("Analysis Complete!")
                st.markdown("### Response:")
                st.write(response)
            
            st.divider()
            
            # Option 2: Custom prompt
            st.markdown("### Or Ask a Custom Question:")
            custom_prompt = st.text_area(
                "Your question about the image:",
                placeholder="e.g., What objects are in this image? Describe the colors...",
                height=150
            )
            
            if st.button("🔍 Analyze with Custom Prompt", use_container_width=True):
                if custom_prompt.strip():
                    with st.spinner("Processing..."):
                        response = gemini.analyze_image(image, custom_prompt)
                    st.success("Done!")
                    st.markdown("### Response:")
                    st.write(response)
                else:
                    st.warning("Please enter a question!")
        else:
            st.info("👆 Upload an image to get started")

# ============================================================
# TAB 2: TEXT CHAT
# ============================================================
elif app_mode == "💬 Text Chat":
    st.markdown('<div class="main-header">💬 Text Chat with Gemini</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Chat with Gemini AI like you would with ChatGPT</div>', unsafe_allow_html=True)
    
    # Display chat history
    st.subheader("Chat History")
    chat_container = st.container()
    
    with chat_container:
        for i, (sender, message) in enumerate(st.session_state.chat_history):
            if sender == "You":
                st.markdown(f"**👤 You:** {message}")
            else:
                st.markdown(f"**🤖 Gemini:** {message}")
    
    st.divider()
    
    # Input section
    st.subheader("Send a Message")
    col1, col2 = st.columns([5, 1])
    
    with col1:
        user_input = st.text_input(
            "Type your message:",
            placeholder="Ask me anything...",
            label_visibility="collapsed"
        )
    
    with col2:
        send_button = st.button("Send", use_container_width=True)
    
    if send_button and user_input.strip():
        # Add user message to history
        st.session_state.chat_history.append(("You", user_input))
        
        # Get Gemini response
        with st.spinner("Thinking..."):
            response = gemini.chat(user_input)
        
        # Add Gemini response to history
        st.session_state.chat_history.append(("Gemini", response))
        
        # Rerun to refresh display
        st.rerun()
    
    # Clear chat button
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()

# ============================================================
# TAB 3: COMBINED ANALYSIS
# ============================================================
elif app_mode == "🎨 Combined Analysis":
    st.markdown('<div class="main-header">🎨 Image + Text Analysis</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Combine image analysis with text context for deeper insights</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Step 1: Upload Image")
        uploaded_file = st.file_uploader(
            "Choose an image...",
            type=["jpg", "jpeg", "png", "gif", "webp"],
            key="combined_upload"
        )
        
        if uploaded_file is not None:
            image = Image.open(uploaded_file)
            st.image(image, caption="Your Image", use_column_width=True)
    
    with col2:
        st.subheader("Step 2: Add Context & Question")
        
        if uploaded_file is not None:
            text_context = st.text_area(
                "Additional context (optional):",
                placeholder="e.g., This is from a medical report, or this is a screenshot from a website...",
                height=100
            )
            
            question = st.text_area(
                "Your question:",
                placeholder="What would you like to know about this image?",
                height=100
            )
            
            if st.button("🚀 Analyze Combined", use_container_width=True):
                if question.strip():
                    with st.spinner("Analyzing..."):
                        response = gemini.image_and_text_analysis(image, text_context, question)
                    st.success("Analysis Complete!")
                    st.markdown("### Response:")
                    st.write(response)
                else:
                    st.warning("Please enter a question!")
        else:
            st.info("👆 Upload an image to get started")

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: #888; font-size: 0.8rem; margin-top: 2rem;'>
    <p>Powered by <strong>Google Gemini AI</strong> | Built with <strong>Streamlit</strong></p>
    <p>⚠️ Ensure your GOOGLE_API_KEY environment variable is set</p>
</div>
""", unsafe_allow_html=True)
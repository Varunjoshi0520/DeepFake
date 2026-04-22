import streamlit as st
from PIL import Image
from api import process_image, process_video
import os
from datetime import datetime

# 1. Page Configuration
st.set_page_config(page_title="AI Deepfake Shield", page_icon="🛡️", layout="wide")

# 2. Professional Glassmorphism & Gradient Styling
st.markdown("""
    <style>
    /* Global Background and Text */
    .main {
        background: radial-gradient(circle at top left, #1a1c24, #0e1117);
    }
    
    /* Header Animation & Styling */
    .header-text {
        background: linear-gradient(90deg, #4facfe, #00f2fe, #4facfe);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shine 3s linear infinite;
        font-weight: 800;
        text-align: center;
    }
    @keyframes shine { to { background-position: 200% center; } }

    /* Button Styling */
    .stButton>button { 
        width: 100%; border-radius: 12px; height: 3.5em; 
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        color: #0e1117 !important; font-weight: 700; border: none;
        box-shadow: 0 4px 15px rgba(0, 242, 254, 0.3);
        transition: all 0.3s ease;
    }
    .stButton>button:hover { 
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0, 242, 254, 0.5);
    }

    /* Professional Card Containers */
    .feature-card {
        background: rgba(255, 255, 255, 0.03);
        padding: 24px; border-radius: 16px; 
        border: 1px solid rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        transition: border 0.3s ease;
    }
    .feature-card:hover { border: 1px solid #4facfe; }

    /* Radio and File Uploader Tweaks */
    .stRadio [data-testid="stMarkdownContainer"] { color: #ffffff !important; font-weight: 600; }
    
    /* Original Result Styling (Enhanced background) */
    .result-box {
        background: rgba(0, 0, 0, 0.3);
        padding: 25px; border-radius: 12px; 
        border-left: 5px solid #4facfe;
    }
    .result { font-weight: bold; }
    </style>
    """, unsafe_allow_html=True)

# --- INTERNAL SETTINGS ---
model_type = "EfficientNetAutoAttB4"
dataset_type = "DFDC"
threshold_val = 0.10
frame_count = 50 
# -------------------------

# Header Section
st.markdown("<h1 class='header-text' style='font-size: 3.5rem;'>🛡️ Deepfake Analysis System</h1>", unsafe_allow_html=True)

st.markdown("""
    <p style='text-align: center; color: #9ca3af; font-size: 1.15rem; max-width: 850px; margin: auto; padding: 10px; line-height: 1.6;'>
    Harnessing spatio-temporal neural networks to detect pixel-level inconsistencies and biometric forgeries across digital media. <br>
    Our system executes a high-fidelity 50-frame forensic analysis to distinguish authentic content from sophisticated AI manipulations.
    </p>
""", unsafe_allow_html=True)

st.write("<br>", unsafe_allow_html=True)
st.divider()

# Main Interaction Area
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown("### 📤 Media Upload")
    file_type = st.radio("Select Input Type:", ("Image", "Video"), horizontal=True)
    uploaded_file = st.file_uploader(f"Drag and drop {file_type.lower()} here", type=["jpg", "jpeg", "png", "mp4"])

    if uploaded_file:
        st.markdown("<div class='feature-card'>", unsafe_allow_html=True)
        if file_type == "Image":
            image = Image.open(uploaded_file)
            st.image(image, caption="Source Preview", use_container_width=True)
        else:
            st.video(uploaded_file)
        st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown("### 🔍 Security Scan")
    if uploaded_file is not None:
        if file_type == "Video":
            st.success(f"High-Depth Video mode active: Analyzing {frame_count} temporal frames.")
        else:
            st.success("Image mode active: Scanning for spatial GAN artifacts.")
            
        if st.button("EXECUTE NEURAL SCAN"):
            with st.spinner("Analyzing biometric patterns..."):
                if file_type == "Image":
                    result, pred = process_image(image=uploaded_file, model=model_type, dataset=dataset_type, threshold=threshold_val)
                else:
                    if not os.path.exists("uploads"): os.makedirs("uploads")
                    video_path = f"uploads/{uploaded_file.name}"
                    with open(video_path, "wb") as f:
                        f.write(uploaded_file.read())
                    result, pred = process_video(video_path, model=model_type, dataset=dataset_type, threshold=threshold_val, frames=frame_count)

            # --- YOUR ORIGINAL OUTPUT TEMPLATE (Placed in a Glass Container) ---
            st.markdown(
                f'''
                <style>
                    .result{{
                        color: {'#ff4b4b' if result == 'fake' else '#6eb52f'};
                        text-transform: uppercase;
                        letter-spacing: 1px;
                    }}
                </style>
                <div class="result-box" style="border-color: {'#ff4b4b' if result == 'fake' else '#6eb52f'};">
                    <h3 style="margin-top:0; color: white;">The given {file_type} is: <span class="result"> {result} </span></h3>
                    <h4 style="margin-bottom:0; color: #9ca3af;">Confidence Score: <span class="result">{(1-pred)*100:.2f}%</span></h4>
                </div>
                ''', unsafe_allow_html=True)
    else:
        st.markdown("""
            <div style="padding: 60px 20px; border: 2px dashed rgba(255,255,255,0.1); border-radius: 16px; text-align: center; color: #8b949e;">
                <h2 style="color: rgba(255,255,255,0.2);">Awaiting Media...</h2>
                <p>Forensic engine on standby.</p>
            </div>
        """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# Impressive Overview Section
st.markdown("### 🛠️ System Overview")
f1, f2, f3 = st.columns(3)
with f1:
    st.markdown("""<div class='feature-card'>
        <h4 style='color: #4facfe;'>Spatial Forensics</h4>
        <p style='color: #8b949e; font-size: 0.95rem;'>Detects GAN-generated artifacts by identifying high-frequency noise patterns and pixel blending inconsistencies.</p>
    </div>""", unsafe_allow_html=True)
with f2:
    st.markdown(f"""<div class='feature-card'>
        <h4 style='color: #4facfe;'>Temporal Consistency</h4>
        <p style='color: #8b949e; font-size: 0.95rem;'>Cross-references frame sequences to identify flickering or unnatural transitions in facial movements.</p>
    </div>""", unsafe_allow_html=True)
with f3:
    st.markdown("""<div class='feature-card'>
        <h4 style='color: #4facfe;'>Biometric Mapping</h4>
        <p style='color: #8b949e; font-size: 0.95rem;'>Uses deep learning to focus on key facial landmarks, ensuring integrity of the eyes, mouth, and facial contours.</p>
    </div>""", unsafe_allow_html=True)

# Footer with Copyright
st.markdown("<br><br>", unsafe_allow_html=True)
st.divider()

curr_year = datetime.now().year
st.markdown(
    f'''
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.7.0/css/font-awesome.min.css">
    <div style="text-align: center; color: #8b949e; padding-bottom: 40px;">
        <p style="margin-bottom: 5px; font-weight: 600;">© {curr_year} Deepfake Shield Project. All Rights Reserved.</p>
        <p style="font-size: 0.95rem;">Developed by <span style="color: white;">Varun Joshi</span> & <span style="color: white;">Harsh Kumar</span></p>
        <div style="margin-top: 15px;">
            <a href="https://github.com/Varunjoshi0520/DeepFake" style="color: #4facfe; text-decoration: none; margin: 0 15px; font-weight: bold;">
                <i class="fa fa-github"></i> GitHub Source
            </a> 
            <span style="color: #6eb52f; margin: 0 15px;">● System Operational</span>
        </div>
    </div>
    ''', unsafe_allow_html=True
)
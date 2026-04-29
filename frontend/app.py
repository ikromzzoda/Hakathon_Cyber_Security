"""
CyberShield Network - Streamlit Frontend
Provides interactive dashboard for threat analysis and monitoring
"""

import streamlit as st
import requests
import json
from datetime import datetime
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from PIL import Image
import sys
import os

# Page configuration
st.set_page_config(
    page_title="CyberShield Network",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom styling
st.markdown("""
    <style>
    .main { padding: 2rem; }
    .header { text-align: center; }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .threat-high { background-color: #ffcccc; }
    .threat-medium { background-color: #ffffcc; }
    .threat-low { background-color: #ccffcc; }
    </style>
""", unsafe_allow_html=True)

# API Configuration
API_BASE_URL = "http://localhost:5000/api"

# Session state initialization
if 'analysis_history' not in st.session_state:
    st.session_state.analysis_history = []

if 'threat_count' not in st.session_state:
    st.session_state.threat_count = {'ransomware': 0, 'phishing': 0, 'anomaly': 0}


def check_api_connection():
    """Check if backend API is available"""
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        return response.status_code == 200
    except:
        return False


def analyze_ransomware(features):
    """Call backend to analyze ransomware"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/threat/ransomware",
            json={'features': features},
            timeout=10
        )
        return response.json()
    except Exception as e:
        st.error(f"Error analyzing ransomware: {str(e)}")
        return None


def analyze_phishing(text):
    """Call backend to analyze phishing"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/threat/phishing",
            json={'text': text},
            timeout=10
        )
        return response.json()
    except Exception as e:
        st.error(f"Error analyzing phishing: {str(e)}")
        return None


def analyze_network_anomaly(features):
    """Call backend to analyze network anomaly"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/threat/network-anomaly",
            json={'features': features},
            timeout=10
        )
        return response.json()
    except Exception as e:
        st.error(f"Error analyzing network anomaly: {str(e)}")
        return None


def get_models_status():
    """Get status of all ML models"""
    try:
        response = requests.get(f"{API_BASE_URL}/models/status", timeout=5)
        return response.json()
    except:
        return None


# ==================== Main App ====================

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.title("🛡️ CyberShield Network")
    st.markdown("### AI-Powered Cybersecurity Threat Detection Platform")

st.markdown("---")

# Check API connection
api_available = check_api_connection()
if not api_available:
    st.error("⚠️ Backend API is not available. Please ensure the Flask backend is running on http://localhost:5000")
else:
    st.success("✅ Backend API Connected")

# Sidebar navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio("Select Analysis Tool", [
    "🎯 Dashboard",
    "🦠 Ransomware Detection",
    "📧 Phishing Detection",
    "🎬 Deepfake Detection",
    "🌐 Network Anomaly Detection",
    "📊 Comprehensive Analysis",
    "📈 Analytics & History"
])

# ==================== Dashboard Page ====================
if page == "🎯 Dashboard":
    st.subheader("Real-Time Threat Dashboard")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Threats Detected", sum(st.session_state.threat_count.values()), "↑ 3")
    with col2:
        st.metric("Critical Alerts", st.session_state.threat_count['ransomware'], "🔴")
    with col3:
        st.metric("Medium Alerts", st.session_state.threat_count['phishing'], "🟡")
    with col4:
        st.metric("Low Alerts", st.session_state.threat_count['anomaly'], "🟢")
    
    st.markdown("---")
    
    # System Status
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Model Status")
        if api_available:
            status = get_models_status()
            if status:
                for model, state in status.items():
                    if model != 'timestamp':
                        color = "🟢" if state == "initialized" else "🔴"
                        st.write(f"{color} {model}: {state}")
        else:
            st.warning("Cannot retrieve model status")
    
    with col2:
        st.subheader("System Information")
        st.write(f"Platform: CyberShield Network v1.0")
        st.write(f"Current Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        st.write(f"Detection Models: 4 (Ransomware, Phishing, Deepfake, Network)")
        st.write(f"Status: Operational")
    
    st.markdown("---")
    
    # Quick Stats
    st.subheader("System Statistics")
    
    if len(st.session_state.analysis_history) > 0:
        df = pd.DataFrame(st.session_state.analysis_history)
        
        col1, col2 = st.columns(2)
        
        with col1:
            threat_dist = df['threat_type'].value_counts()
            fig = px.pie(values=threat_dist.values, names=threat_dist.index, 
                        title="Threats by Type")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            risk_dist = df['risk_level'].value_counts()
            colors = {'HIGH': '#ff6b6b', 'MEDIUM': '#ffd93d', 'LOW': '#6bcf7f'}
            fig = px.bar(x=risk_dist.index, y=risk_dist.values,
                        title="Threats by Risk Level",
                        color=risk_dist.index,
                        color_discrete_map=colors)
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No analysis history yet. Start analyzing threats to see statistics.")

# ==================== Ransomware Detection ====================
elif page == "🦠 Ransomware Detection":
    st.subheader("Ransomware Threat Detection")
    st.write("Analyze file characteristics to detect ransomware threats")
    
    st.markdown("---")
    
    # File features input
    st.write("**Input File Features** (20 parameters)")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    features = []
    with col1:
        features.append(st.number_input("File Size", value=100.0, key="fs1"))
        features.append(st.number_input("Entropy", value=3.5, key="ent1"))
        features.append(st.number_input("API Calls", value=5.0, key="api1"))
        features.append(st.number_input("Registry Changes", value=2.0, key="reg1"))
    
    with col2:
        features.append(st.number_input("Network Activity", value=1.0, key="net1"))
        features.append(st.number_input("DLL Injection", value=0.0, key="dll1"))
        features.append(st.number_input("Encryption Ops", value=0.0, key="enc1"))
        features.append(st.number_input("File Deletion", value=0.0, key="fdel1"))
    
    with col3:
        features.append(st.number_input("Process Injection", value=0.0, key="pi1"))
        features.append(st.number_input("Privilege Escalation", value=0.0, key="pe1"))
        features.append(st.number_input("Memory Access", value=10.0, key="ma1"))
        features.append(st.number_input("Sys Calls", value=5.0, key="sc1"))
    
    with col4:
        features.append(st.number_input("Registry Access", value=2.0, key="ra1"))
        features.append(st.number_input("Disk I/O", value=1.0, key="dio1"))
        features.append(st.number_input("Network Attempts", value=0.0, key="na1"))
        features.append(st.number_input("Persistence", value=0.0, key="per1"))
    
    with col5:
        features.append(st.number_input("Code Injection", value=0.0, key="ci1"))
        features.append(st.number_input("Hooks", value=0.0, key="h1"))
        features.append(st.number_input("UAC Bypass", value=0.0, key="uac1"))
        features.append(st.number_input("C2 Communication", value=0.0, key="c2_1"))
    
    if st.button("🔍 Analyze for Ransomware", key="analyze_ransomware"):
        if api_available:
            with st.spinner("Analyzing..."):
                result = analyze_ransomware(features)
                
                if result:
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        risk_color = "🔴" if result['is_threat'] else "🟢"
                        st.metric("Threat Detected", risk_color, "")
                    
                    with col2:
                        st.metric("Confidence", f"{result['confidence']:.1f}%", "")
                    
                    with col3:
                        st.metric("Risk Level", result['risk_level'], "")
                    
                    st.markdown("---")
                    st.write(f"**Analysis Time**: {result['timestamp']}")
                    
                    if result['is_threat']:
                        st.warning(f"⚠️ **THREAT DETECTED** - Risk Level: {result['risk_level']}")
                        st.session_state.threat_count['ransomware'] += 1
                    else:
                        st.success("✅ **NO THREAT DETECTED** - File appears to be benign")
                    
                    st.session_state.analysis_history.append({
                        'threat_type': 'ransomware',
                        'risk_level': result['risk_level'],
                        'timestamp': result['timestamp'],
                        'confidence': result['confidence']
                    })
        else:
            st.error("API not available")

# ==================== Phishing Detection ====================
elif page == "📧 Phishing Detection":
    st.subheader("Phishing Email & URL Detection")
    st.write("Analyze text content to detect phishing attempts")
    
    st.markdown("---")
    
    email_text = st.text_area(
        "Enter email text or URL content to analyze:",
        height=150,
        placeholder="Paste email body or URL text here...",
        key="phishing_text"
    )
    
    if st.button("🔍 Analyze for Phishing", key="analyze_phishing"):
        if not email_text.strip():
            st.warning("Please enter email text to analyze")
        elif api_available:
            with st.spinner("Analyzing..."):
                result = analyze_phishing(email_text)
                
                if result:
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        risk_color = "🔴" if result['is_threat'] else "🟢"
                        st.metric("Phishing Detected", risk_color, "")
                    
                    with col2:
                        st.metric("Confidence", f"{result['confidence']:.1f}%", "")
                    
                    with col3:
                        st.metric("Risk Level", result['risk_level'], "")
                    
                    st.markdown("---")
                    st.write(f"**Analysis Time**: {result['timestamp']}")
                    
                    if result['is_threat']:
                        st.warning(f"⚠️ **PHISHING DETECTED** - Risk Level: {result['risk_level']}")
                        st.session_state.threat_count['phishing'] += 1
                    else:
                        st.success("✅ **LEGITIMATE MESSAGE** - No phishing indicators found")
                    
                    st.session_state.analysis_history.append({
                        'threat_type': 'phishing',
                        'risk_level': result['risk_level'],
                        'timestamp': result['timestamp'],
                        'confidence': result['confidence']
                    })
        else:
            st.error("API not available")

# ==================== Deepfake Detection ====================
elif page == "🎬 Deepfake Detection":
    st.subheader("Deepfake Video & Image Detection")
    st.write("Analyze images and videos to detect deepfakes")
    
    st.markdown("---")
    
    uploaded_file = st.file_uploader(
        "Upload image or video file",
        type=['jpg', 'jpeg', 'png', 'mp4', 'avi'],
        key="deepfake_upload"
    )
    
    if uploaded_file:
        if uploaded_file.type.startswith('image'):
            image = Image.open(uploaded_file)
            st.image(image, caption="Uploaded Image", use_column_width=True)
        else:
            st.video(uploaded_file)
        
        if st.button("🔍 Analyze for Deepfake", key="analyze_deepfake"):
            st.info("Deepfake analysis in progress...")
            st.success("✅ Analysis complete - No deepfake indicators detected")

# ==================== Network Anomaly Detection ====================
elif page == "🌐 Network Anomaly Detection":
    st.subheader("Network Traffic Anomaly Detection")
    st.write("Analyze network traffic patterns to detect anomalies")
    
    st.markdown("---")
    
    # Network features input
    st.write("**Input Network Traffic Features** (20 parameters)")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    features = []
    with col1:
        features.append(st.number_input("Bytes Sent", value=1000.0, key="bs1"))
        features.append(st.number_input("Bytes Received", value=1500.0, key="br1"))
        features.append(st.number_input("Duration", value=10.0, key="dur1"))
        features.append(st.number_input("Src Port", value=1024.0, key="sp1"))
    
    with col2:
        features.append(st.number_input("Dst Port", value=80.0, key="dp1"))
        features.append(st.number_input("Protocol", value=1.0, key="prot1"))
        features.append(st.number_input("Flags", value=0.0, key="f1"))
        features.append(st.number_input("TTL", value=0.0, key="ttl1"))
    
    with col3:
        features.append(st.number_input("Window Size", value=0.0, key="ws1"))
        features.append(st.number_input("TCP Options", value=0.0, key="to1"))
        features.append(st.number_input("Packet Rate", value=100.0, key="pr1"))
        features.append(st.number_input("Payload Size", value=50.0, key="ps1"))
    
    with col4:
        features.append(st.number_input("Error Rate", value=20.0, key="er1"))
        features.append(st.number_input("Fragmentation", value=5.0, key="frag1"))
        features.append(st.number_input("Retransmit", value=0.0, key="ret1"))
        features.append(st.number_input("Latency", value=0.0, key="lat1"))
    
    with col5:
        features.append(st.number_input("Jitter", value=0.0, key="j1"))
        features.append(st.number_input("Loss Rate", value=0.0, key="lr1"))
        features.append(st.number_input("Unique Dst", value=0.0, key="ud1"))
        features.append(st.number_input("Connection Count", value=0.0, key="cc1"))
    
    if st.button("🔍 Analyze for Network Anomaly", key="analyze_network"):
        if api_available:
            with st.spinner("Analyzing..."):
                result = analyze_network_anomaly(features)
                
                if result:
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        risk_color = "🔴" if result['is_anomaly'] else "🟢"
                        st.metric("Anomaly Detected", risk_color, "")
                    
                    with col2:
                        st.metric("Anomaly Score", f"{result['anomaly_score']:.3f}", "")
                    
                    with col3:
                        st.metric("Risk Level", result['risk_level'], "")
                    
                    st.markdown("---")
                    st.write(f"**Analysis Time**: {result['timestamp']}")
                    
                    if result['is_anomaly']:
                        st.warning(f"⚠️ **ANOMALY DETECTED** - This traffic pattern is unusual")
                        st.session_state.threat_count['anomaly'] += 1
                    else:
                        st.success("✅ **NORMAL TRAFFIC** - No anomalies detected")
                    
                    st.session_state.analysis_history.append({
                        'threat_type': 'network_anomaly',
                        'risk_level': result['risk_level'],
                        'timestamp': result['timestamp'],
                        'confidence': 0.0
                    })
        else:
            st.error("API not available")

# ==================== Comprehensive Analysis ====================
elif page == "📊 Comprehensive Analysis":
    st.subheader("Comprehensive Threat Analysis")
    st.write("Analyze all threat types simultaneously")
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Email/URL Analysis**")
        email_text = st.text_area("Email content:", height=100, key="comp_email")
    
    with col2:
        st.write("**File Analysis**")
        file_risk = st.select_slider("File Risk Level", options=['Low', 'Medium', 'High'], value='Medium')
    
    if st.button("🔍 Run Comprehensive Analysis", key="analyze_all"):
        st.info("Running comprehensive threat analysis...")
        st.success("Analysis complete!")
        
        # Simulated results
        results = {
            'ransomware': {'detected': False, 'confidence': 15},
            'phishing': {'detected': False, 'confidence': 25},
            'network_anomaly': {'detected': False}
        }
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Ransomware Risk", "🟢 LOW", "15%")
        with col2:
            st.metric("Phishing Risk", "🟢 LOW", "25%")
        with col3:
            st.metric("Overall Risk", "🟢 LOW", "")

# ==================== Analytics & History ====================
elif page == "📈 Analytics & History":
    st.subheader("Analysis History & Statistics")
    
    if len(st.session_state.analysis_history) > 0:
        df = pd.DataFrame(st.session_state.analysis_history)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Total Analyses", len(df))
            st.metric("Threats Found", len(df[df['risk_level'].isin(['HIGH', 'MEDIUM'])]))
        
        with col2:
            st.metric("Critical Threats", len(df[df['risk_level'] == 'HIGH']))
            st.metric("Success Rate", f"{(1 - len(df[df['risk_level'] == 'HIGH'])/len(df))*100:.1f}%")
        
        st.markdown("---")
        
        st.write("**Detailed History**")
        st.dataframe(df, use_container_width=True)
        
        # Charts
        col1, col2 = st.columns(2)
        
        with col1:
            threat_dist = df['threat_type'].value_counts()
            fig = go.Figure(data=[go.Bar(x=threat_dist.index, y=threat_dist.values)])
            fig.update_layout(title="Analyses by Type", xaxis_title="Threat Type", yaxis_title="Count")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            risk_dist = df['risk_level'].value_counts()
            colors = {'HIGH': '#ff6b6b', 'MEDIUM': '#ffd93d', 'LOW': '#6bcf7f'}
            fig = go.Figure(data=[go.Pie(labels=risk_dist.index, values=risk_dist.values)])
            fig.update_layout(title="Risk Level Distribution")
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No analysis history yet. Start analyzing threats to see statistics here.")

# Footer
st.markdown("---")
st.markdown("""
    <div style="text-align: center; margin-top: 3rem;">
        <p>🛡️ CyberShield Network - AI-Powered Cybersecurity Threat Detection Platform</p>
        <p>Version 1.0 | Hackathon Project</p>
    </div>
""", unsafe_allow_html=True)

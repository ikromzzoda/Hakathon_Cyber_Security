"""
Frontend utility functions for Streamlit app
"""

import requests
import streamlit as st
from typing import Dict, List, Optional
import json


class APIClient:
    """Client for interacting with backend API"""
    
    def __init__(self, base_url: str = "http://localhost:5000/api"):
        self.base_url = base_url
    
    def health_check(self) -> bool:
        """Check if API is available"""
        try:
            response = requests.get(f"{self.base_url}/health", timeout=5)
            return response.status_code == 200
        except:
            return False
    
    def detect_ransomware(self, features: List[float]) -> Optional[Dict]:
        """Detect ransomware"""
        try:
            response = requests.post(
                f"{self.base_url}/threat/ransomware",
                json={'features': features},
                timeout=10
            )
            return response.json() if response.status_code == 200 else None
        except Exception as e:
            st.error(f"API Error: {str(e)}")
            return None
    
    def detect_phishing(self, text: str) -> Optional[Dict]:
        """Detect phishing"""
        try:
            response = requests.post(
                f"{self.base_url}/threat/phishing",
                json={'text': text},
                timeout=10
            )
            return response.json() if response.status_code == 200 else None
        except Exception as e:
            st.error(f"API Error: {str(e)}")
            return None
    
    def detect_network_anomaly(self, features: List[float]) -> Optional[Dict]:
        """Detect network anomaly"""
        try:
            response = requests.post(
                f"{self.base_url}/threat/network-anomaly",
                json={'features': features},
                timeout=10
            )
            return response.json() if response.status_code == 200 else None
        except Exception as e:
            st.error(f"API Error: {str(e)}")
            return None
    
    def get_model_status(self) -> Optional[Dict]:
        """Get model status"""
        try:
            response = requests.get(f"{self.base_url}/models/status", timeout=5)
            return response.json() if response.status_code == 200 else None
        except:
            return None


class ResultFormatter:
    """Format analysis results for display"""
    
    @staticmethod
    def format_threat_result(result: Dict) -> str:
        """Format threat detection result"""
        threat_type = result.get('threat_type', 'Unknown')
        is_threat = result.get('is_threat', False)
        confidence = result.get('confidence', 0)
        risk_level = result.get('risk_level', 'UNKNOWN')
        
        status = "🔴 THREAT" if is_threat else "🟢 SAFE"
        
        return f"""
        **Analysis Result**
        - Status: {status}
        - Type: {threat_type}
        - Confidence: {confidence:.1f}%
        - Risk Level: {risk_level}
        """
    
    @staticmethod
    def get_risk_color(risk_level: str) -> str:
        """Get color for risk level"""
        colors = {
            'HIGH': '#ff6b6b',
            'MEDIUM': '#ffd93d',
            'LOW': '#6bcf7f',
            'CRITICAL': '#cc0000'
        }
        return colors.get(risk_level, '#gray')


def validate_features(features: List[float], expected_count: int) -> bool:
    """Validate feature input"""
    if not isinstance(features, list):
        return False
    
    if len(features) != expected_count:
        return False
    
    return all(isinstance(f, (int, float)) for f in features)


def save_analysis_to_history(history: List[Dict], new_analysis: Dict) -> List[Dict]:
    """Save analysis to history"""
    history.append(new_analysis)
    return history[-100:]  # Keep last 100 analyses

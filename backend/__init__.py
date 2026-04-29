# Backend __init__.py

"""
CyberShield Network Backend
AI-Powered Cybersecurity Threat Detection System
"""

__version__ = "1.0.0"
__author__ = "Hackathon Team"
__description__ = "AI-powered cybersecurity threat detection platform"

from .config import config, get_config
from .detectors.ransomware_detector import RansomwareDetectionEngine
from .detectors.phishing_detector import PhishingDetectionEngine
from .detectors.deepfake_detector import DeepfakeDetectionEngine
from .detectors.network_anomaly_detector import NetworkAnomalyDetectionEngine

__all__ = [
    'config',
    'get_config',
    'RansomwareDetectionEngine',
    'PhishingDetectionEngine',
    'DeepfakeDetectionEngine',
    'NetworkAnomalyDetectionEngine'
]

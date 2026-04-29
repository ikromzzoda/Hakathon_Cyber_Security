"""
Utility functions for backend processing
"""

import numpy as np
import logging
from typing import List, Tuple, Dict

logger = logging.getLogger(__name__)


def normalize_features(features: np.ndarray, method='minmax') -> np.ndarray:
    """
    Normalize feature values
    
    Args:
        features: Input features array
        method: 'minmax' or 'zscore'
    
    Returns:
        Normalized features
    """
    if method == 'minmax':
        min_vals = np.min(features, axis=0)
        max_vals = np.max(features, axis=0)
        return (features - min_vals) / (max_vals - min_vals + 1e-8)
    
    elif method == 'zscore':
        mean = np.mean(features, axis=0)
        std = np.std(features, axis=0)
        return (features - mean) / (std + 1e-8)
    
    return features


def extract_file_features(file_path: str) -> List[float]:
    """
    Extract features from file for ransomware detection
    
    Args:
        file_path: Path to file
    
    Returns:
        List of extracted features
    """
    try:
        import os
        
        features = []
        
        # File size
        file_size = os.path.getsize(file_path)
        features.append(float(file_size))
        
        # File entropy (approximate)
        with open(file_path, 'rb') as f:
            file_bytes = f.read(1000)  # Read first 1000 bytes
            entropy = calculate_entropy(file_bytes)
            features.append(entropy)
        
        # Extension type
        _, ext = os.path.splitext(file_path)
        features.extend([0.0] * 18)  # Placeholder for other features
        
        return features
    
    except Exception as e:
        logger.error(f"Error extracting file features: {str(e)}")
        return [0.0] * 20


def calculate_entropy(data: bytes) -> float:
    """Calculate Shannon entropy of data"""
    if not data:
        return 0.0
    
    entropy = 0
    for i in range(256):
        freq = data.count(bytes([i])) / len(data)
        if freq > 0:
            entropy -= freq * np.log2(freq)
    
    return entropy


def extract_text_features(text: str) -> Dict[str, float]:
    """
    Extract features from text for phishing detection
    
    Args:
        text: Input text
    
    Returns:
        Dictionary of features
    """
    features = {
        'length': len(text),
        'word_count': len(text.split()),
        'url_count': text.count('http'),
        'suspicious_keywords': sum(1 for keyword in ['urgent', 'verify', 'confirm', 'click', 'now', 'immediately']
                                   if keyword.lower() in text.lower()),
        'uppercase_ratio': sum(1 for c in text if c.isupper()) / len(text) if text else 0,
        'digit_count': sum(1 for c in text if c.isdigit()),
        'special_char_count': sum(1 for c in text if not c.isalnum() and not c.isspace()),
    }
    
    return features


def log_analysis(threat_type: str, result: Dict) -> None:
    """Log analysis result"""
    logger.info(f"Analysis: {threat_type} | Risk: {result.get('risk_level', 'UNKNOWN')} | Confidence: {result.get('confidence', 0):.2f}%")


class ThreatProcessor:
    """Process and aggregate threat analysis results"""
    
    def __init__(self):
        self.results_cache = []
    
    def process_result(self, threat_type: str, result: Dict) -> Dict:
        """Process a single threat analysis result"""
        processed = {
            'threat_type': threat_type,
            'timestamp': result.get('timestamp'),
            'is_threat': result.get('is_threat', result.get('is_anomaly', False)),
            'confidence': result.get('confidence', 0),
            'risk_level': result.get('risk_level', 'UNKNOWN'),
            'threat_score': result.get('threat_score', result.get('anomaly_score', 0))
        }
        
        self.results_cache.append(processed)
        return processed
    
    def aggregate_results(self) -> Dict:
        """Aggregate all cached results"""
        if not self.results_cache:
            return {'status': 'no_results'}
        
        total_threats = sum(1 for r in self.results_cache if r['is_threat'])
        avg_confidence = np.mean([r['confidence'] for r in self.results_cache if r['confidence'] > 0])
        high_risk = sum(1 for r in self.results_cache if r['risk_level'] == 'HIGH')
        
        return {
            'total_analyses': len(self.results_cache),
            'threats_detected': total_threats,
            'average_confidence': avg_confidence,
            'high_risk_count': high_risk,
            'overall_risk': 'CRITICAL' if high_risk > 1 else 'HIGH' if high_risk > 0 else 'LOW'
        }
    
    def clear_cache(self):
        """Clear results cache"""
        self.results_cache = []

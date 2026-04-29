"""
Main Flask API for CyberShield Network
Provides endpoints for threat detection across all domains
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import logging
from datetime import datetime
import os
import sys

# Add backend to path
sys.path.insert(0, os.path.dirname(__file__))

from config import config
from detectors.ransomware_detector import RansomwareDetectionEngine, generate_synthetic_ransomware_data
from detectors.phishing_detector import PhishingDetectionEngine, generate_synthetic_phishing_data
from detectors.deepfake_detector import DeepfakeDetectionEngine, generate_synthetic_deepfake_data
from detectors.network_anomaly_detector import NetworkAnomalyDetectionEngine, generate_synthetic_network_data

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
CORS(app, origins=config.CORS_ORIGINS)

# Initialize detection engines
ransomware_engine = None
phishing_engine = None
deepfake_engine = None
network_engine = None


def initialize_models():
    """Initialize all detection models"""
    global ransomware_engine, phishing_engine, deepfake_engine, network_engine
    
    logger.info("Initializing threat detection models...")
    
    try:
        # Ransomware Detector
        if config.ENABLE_RANSOMWARE_DETECTION:
            logger.info("Training Ransomware Detector...")
            ransomware_engine = RansomwareDetectionEngine(device=config.DEVICE, epochs=config.EPOCHS)
            X, y = generate_synthetic_ransomware_data(1000)
            split_idx = int(0.8 * len(X))
            ransomware_engine.train(X[:split_idx], y[:split_idx])
        
        # Phishing Detector
        if config.ENABLE_PHISHING_DETECTION:
            logger.info("Training Phishing Detector...")
            phishing_engine = PhishingDetectionEngine(device=config.DEVICE, epochs=config.EPOCHS)
            texts, y = generate_synthetic_phishing_data(1000)
            split_idx = int(0.8 * len(texts))
            phishing_engine.train(texts[:split_idx], y[:split_idx])
        
        # Deepfake Detector
        if config.ENABLE_DEEPFAKE_DETECTION:
            logger.info("Training Deepfake Detector...")
            deepfake_engine = DeepfakeDetectionEngine(device=config.DEVICE, epochs=10)
            X, y = generate_synthetic_deepfake_data(200)
            split_idx = int(0.8 * len(X))
            deepfake_engine.train(X[:split_idx], y[:split_idx])
        
        # Network Anomaly Detector
        if config.ENABLE_NETWORK_ANOMALY_DETECTION:
            logger.info("Training Network Anomaly Detector...")
            network_engine = NetworkAnomalyDetectionEngine(device=config.DEVICE, epochs=config.EPOCHS)
            X = generate_synthetic_network_data(1000)
            split_idx = int(0.8 * len(X))
            network_engine.train(X[:split_idx])
        
        logger.info("All models initialized successfully!")
        
    except Exception as e:
        logger.error(f"Error initializing models: {str(e)}")
        raise


# ==================== API Routes ====================

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'service': 'CyberShield Network API'
    })


@app.route('/api/threat/ransomware', methods=['POST'])
def detect_ransomware():
    """
    Detect ransomware threats
    Expects: file_features (list of numeric features)
    """
    try:
        if not ransomware_engine:
            return jsonify({'error': 'Ransomware detector not initialized'}), 503
        
        data = request.get_json()
        features = data.get('features')
        
        if not features:
            return jsonify({'error': 'Missing features'}), 400
        
        predictions, probabilities = ransomware_engine.predict([features])
        threat_scores = ransomware_engine.get_threat_score([features])
        
        is_malware = bool(predictions[0])
        confidence = float(probabilities[0][1]) * 100
        
        return jsonify({
            'threat_type': 'ransomware',
            'is_threat': is_malware,
            'confidence': confidence,
            'threat_score': float(threat_scores[0]),
            'risk_level': 'HIGH' if is_malware and confidence > 80 else 'MEDIUM' if confidence > 50 else 'LOW',
            'timestamp': datetime.now().isoformat()
        })
    
    except Exception as e:
        logger.error(f"Error in ransomware detection: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/threat/phishing', methods=['POST'])
def detect_phishing():
    """
    Detect phishing emails and URLs
    Expects: text (email or URL text)
    """
    try:
        if not phishing_engine:
            return jsonify({'error': 'Phishing detector not initialized'}), 503
        
        data = request.get_json()
        text = data.get('text')
        
        if not text:
            return jsonify({'error': 'Missing text'}), 400
        
        predictions, probabilities = phishing_engine.predict([text])
        threat_scores = phishing_engine.get_threat_score([text])
        
        is_phishing = bool(predictions[0])
        confidence = float(probabilities[0][1]) * 100
        
        return jsonify({
            'threat_type': 'phishing',
            'is_threat': is_phishing,
            'confidence': confidence,
            'threat_score': float(threat_scores[0]),
            'risk_level': 'HIGH' if is_phishing and confidence > 80 else 'MEDIUM' if confidence > 50 else 'LOW',
            'timestamp': datetime.now().isoformat()
        })
    
    except Exception as e:
        logger.error(f"Error in phishing detection: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/threat/deepfake', methods=['POST'])
def detect_deepfake():
    """
    Detect deepfake videos and images
    Expects: image_path (path to image file)
    """
    try:
        if not deepfake_engine:
            return jsonify({'error': 'Deepfake detector not initialized'}), 503
        
        # Implementation would handle image upload/processing
        return jsonify({
            'threat_type': 'deepfake',
            'is_threat': False,
            'confidence': 0.0,
            'threat_score': 0.0,
            'risk_level': 'LOW',
            'message': 'Image processing endpoint - configure with your image handling',
            'timestamp': datetime.now().isoformat()
        })
    
    except Exception as e:
        logger.error(f"Error in deepfake detection: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/threat/network-anomaly', methods=['POST'])
def detect_network_anomaly():
    """
    Detect network anomalies
    Expects: traffic_features (list of numeric features)
    """
    try:
        if not network_engine:
            return jsonify({'error': 'Network anomaly detector not initialized'}), 503
        
        data = request.get_json()
        features = data.get('features')
        
        if not features:
            return jsonify({'error': 'Missing features'}), 400
        
        predictions, scores = network_engine.predict([features])
        anomaly_scores = network_engine.get_anomaly_score([features])
        
        is_anomalous = bool(predictions[0])
        anomaly_score = float(anomaly_scores[0])
        
        return jsonify({
            'threat_type': 'network_anomaly',
            'is_anomaly': is_anomalous,
            'anomaly_score': anomaly_score,
            'risk_level': 'HIGH' if is_anomalous else 'LOW',
            'timestamp': datetime.now().isoformat()
        })
    
    except Exception as e:
        logger.error(f"Error in network anomaly detection: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/threat/analyze-all', methods=['POST'])
def analyze_all_threats():
    """
    Comprehensive threat analysis
    Analyzes input for all types of threats
    """
    try:
        data = request.get_json()
        results = {
            'timestamp': datetime.now().isoformat(),
            'overall_risk': 'LOW',
            'threats_detected': [],
            'analysis': {}
        }
        
        threat_count = 0
        
        # Ransomware analysis
        if ransomware_engine and data.get('ransomware_features'):
            predictions, probs = ransomware_engine.predict([data['ransomware_features']])
            if predictions[0]:
                threat_count += 1
                results['threats_detected'].append('ransomware')
            results['analysis']['ransomware'] = {
                'detected': bool(predictions[0]),
                'confidence': float(probs[0][1]) * 100
            }
        
        # Phishing analysis
        if phishing_engine and data.get('text'):
            predictions, probs = phishing_engine.predict([data['text']])
            if predictions[0]:
                threat_count += 1
                results['threats_detected'].append('phishing')
            results['analysis']['phishing'] = {
                'detected': bool(predictions[0]),
                'confidence': float(probs[0][1]) * 100
            }
        
        # Network anomaly analysis
        if network_engine and data.get('network_features'):
            predictions, _ = network_engine.predict([data['network_features']])
            if predictions[0]:
                threat_count += 1
                results['threats_detected'].append('network_anomaly')
            results['analysis']['network_anomaly'] = {
                'detected': bool(predictions[0])
            }
        
        # Calculate overall risk
        if threat_count >= 2:
            results['overall_risk'] = 'CRITICAL'
        elif threat_count == 1:
            results['overall_risk'] = 'HIGH'
        else:
            results['overall_risk'] = 'LOW'
        
        return jsonify(results)
    
    except Exception as e:
        logger.error(f"Error in comprehensive analysis: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/models/status', methods=['GET'])
def model_status():
    """Get status of all models"""
    return jsonify({
        'ransomware_detector': 'initialized' if ransomware_engine else 'not_initialized',
        'phishing_detector': 'initialized' if phishing_engine else 'not_initialized',
        'deepfake_detector': 'initialized' if deepfake_engine else 'not_initialized',
        'network_anomaly_detector': 'initialized' if network_engine else 'not_initialized',
        'timestamp': datetime.now().isoformat()
    })


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error', 'details': str(error)}), 500


if __name__ == '__main__':
    try:
        initialize_models()
        logger.info(f"Starting CyberShield Network API on {config.BACKEND_HOST}:{config.BACKEND_PORT}")
        app.run(
            host=config.BACKEND_HOST,
            port=config.BACKEND_PORT,
            debug=config.DEBUG
        )
    except Exception as e:
        logger.error(f"Failed to start API: {str(e)}")
        sys.exit(1)

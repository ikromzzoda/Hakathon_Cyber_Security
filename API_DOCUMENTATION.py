"""
API Documentation for CyberShield Network

All endpoints require POST requests with JSON body
Base URL: http://localhost:5000/api
"""

# ==================== ENDPOINTS ====================

ENDPOINTS = {
    "health": {
        "method": "GET",
        "path": "/health",
        "description": "Check API health status",
        "request_body": None,
        "response": {
            "status": "healthy",
            "timestamp": "2024-04-29T10:30:00.000000",
            "service": "CyberShield Network API"
        }
    },
    
    "ransomware": {
        "method": "POST",
        "path": "/threat/ransomware",
        "description": "Detect ransomware threats",
        "request_body": {
            "features": [100, 3.5, 5, 2, 1, 0, 0, 0, 0, 0, 10, 5, 2, 1, 0, 0, 0, 0, 0, 0]
        },
        "response": {
            "threat_type": "ransomware",
            "is_threat": False,
            "confidence": 25.5,
            "threat_score": 0.123,
            "risk_level": "LOW",
            "timestamp": "2024-04-29T10:30:00.000000"
        },
        "features_description": [
            "file_size",
            "entropy",
            "api_calls",
            "registry_changes",
            "network_activity",
            "dll_injection",
            "encryption_ops",
            "file_deletion",
            "process_injection",
            "privilege_escalation",
            "memory_access",
            "system_calls",
            "registry_access",
            "disk_io",
            "network_attempts",
            "persistence",
            "code_injection",
            "hooks",
            "uac_bypass",
            "c2_communication"
        ]
    },
    
    "phishing": {
        "method": "POST",
        "path": "/threat/phishing",
        "description": "Detect phishing emails and URLs",
        "request_body": {
            "text": "Your account requires verification. Click here immediately..."
        },
        "response": {
            "threat_type": "phishing",
            "is_threat": True,
            "confidence": 87.3,
            "threat_score": 0.873,
            "risk_level": "HIGH",
            "timestamp": "2024-04-29T10:30:00.000000"
        }
    },
    
    "deepfake": {
        "method": "POST",
        "path": "/threat/deepfake",
        "description": "Detect deepfake images and videos",
        "request_body": {
            "image_path": "/path/to/image.jpg"
        },
        "response": {
            "threat_type": "deepfake",
            "is_threat": False,
            "confidence": 12.5,
            "threat_score": 0.125,
            "risk_level": "LOW",
            "timestamp": "2024-04-29T10:30:00.000000"
        }
    },
    
    "network_anomaly": {
        "method": "POST",
        "path": "/threat/network-anomaly",
        "description": "Detect network traffic anomalies",
        "request_body": {
            "features": [1000, 1500, 10, 1024, 80, 1, 0, 0, 0, 0, 100, 50, 20, 5, 0, 0, 0, 0, 0, 0]
        },
        "response": {
            "threat_type": "network_anomaly",
            "is_anomaly": False,
            "anomaly_score": 0.234,
            "risk_level": "LOW",
            "timestamp": "2024-04-29T10:30:00.000000"
        },
        "features_description": [
            "bytes_sent",
            "bytes_received",
            "duration",
            "src_port",
            "dst_port",
            "protocol",
            "flags",
            "ttl",
            "window_size",
            "tcp_options",
            "packet_rate",
            "payload_size",
            "error_rate",
            "fragmentation",
            "retransmit",
            "latency",
            "jitter",
            "loss_rate",
            "unique_destinations",
            "connection_count"
        ]
    },
    
    "analyze_all": {
        "method": "POST",
        "path": "/threat/analyze-all",
        "description": "Comprehensive analysis across all threats",
        "request_body": {
            "ransomware_features": [100, 3.5, 5, 2, 1, 0, 0, 0, 0, 0, 10, 5, 2, 1, 0, 0, 0, 0, 0, 0],
            "text": "Email content to analyze",
            "network_features": [1000, 1500, 10, 1024, 80, 1, 0, 0, 0, 0, 100, 50, 20, 5, 0, 0, 0, 0, 0, 0]
        },
        "response": {
            "timestamp": "2024-04-29T10:30:00.000000",
            "overall_risk": "LOW",
            "threats_detected": [],
            "analysis": {
                "ransomware": {
                    "detected": False,
                    "confidence": 25.5
                },
                "phishing": {
                    "detected": False,
                    "confidence": 15.2
                },
                "network_anomaly": {
                    "detected": False
                }
            }
        }
    },
    
    "model_status": {
        "method": "GET",
        "path": "/models/status",
        "description": "Get ML models status",
        "request_body": None,
        "response": {
            "ransomware_detector": "initialized",
            "phishing_detector": "initialized",
            "deepfake_detector": "initialized",
            "network_anomaly_detector": "initialized",
            "timestamp": "2024-04-29T10:30:00.000000"
        }
    }
}

# ==================== EXAMPLE USAGE ====================

"""
PYTHON REQUESTS EXAMPLE:

import requests
import json

# Ransomware Detection
response = requests.post(
    'http://localhost:5000/api/threat/ransomware',
    json={'features': [100, 3.5, 5, 2, 1, ...]},
    timeout=10
)
result = response.json()
print(f"Threat: {result['is_threat']}")
print(f"Confidence: {result['confidence']}%")

# Phishing Detection  
response = requests.post(
    'http://localhost:5000/api/threat/phishing',
    json={'text': 'Your account needs verification...'},
    timeout=10
)
result = response.json()
print(f"Phishing: {result['is_threat']}")

# Network Anomaly Detection
response = requests.post(
    'http://localhost:5000/api/threat/network-anomaly',
    json={'features': [1000, 1500, 10, 1024, ...]},
    timeout=10
)
result = response.json()
print(f"Anomaly: {result['is_anomaly']}")
"""

# ==================== ERROR RESPONSES ====================

ERROR_RESPONSES = {
    400: {
        "error": "Missing features",
        "description": "Required field is missing from request"
    },
    404: {
        "error": "Endpoint not found",
        "description": "The requested endpoint does not exist"
    },
    500: {
        "error": "Internal server error",
        "details": "Error details...",
        "description": "Server error occurred during processing"
    },
    503: {
        "error": "Model not initialized",
        "description": "The requested model has not been initialized"
    }
}

# ==================== RISK LEVELS ====================

RISK_LEVELS = {
    "LOW": {
        "description": "No significant threat detected",
        "confidence_threshold": "< 50%",
        "action": "No action required"
    },
    "MEDIUM": {
        "description": "Potential threat detected, monitor closely",
        "confidence_threshold": "50-75%",
        "action": "Review and investigate"
    },
    "HIGH": {
        "description": "Significant threat detected",
        "confidence_threshold": "> 75%",
        "action": "Take immediate action"
    },
    "CRITICAL": {
        "description": "Multiple threats detected, immediate action required",
        "confidence_threshold": "> 80% on multiple threats",
        "action": "Isolate and block immediately"
    }
}

if __name__ == "__main__":
    import json
    print("CyberShield Network API Documentation\n")
    print("="*50)
    for endpoint_name, endpoint_info in ENDPOINTS.items():
        print(f"\n{endpoint_name.upper()}")
        print(f"Method: {endpoint_info['method']}")
        print(f"Path: {endpoint_info['path']}")
        print(f"Description: {endpoint_info['description']}")

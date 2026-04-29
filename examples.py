"""
Example API Usage for CyberShield Network

This script demonstrates how to use the CyberShield Network API
"""

import requests
import json
import numpy as np

# API Configuration
API_BASE_URL = "http://localhost:5000/api"
TIMEOUT = 10


def check_api_health():
    """Check if API is running"""
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=TIMEOUT)
        if response.status_code == 200:
            print("✅ API is healthy and running")
            return True
        else:
            print("❌ API returned error status")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to API. Make sure backend is running on http://localhost:5000")
        return False


def example_ransomware_detection():
    """Example: Ransomware detection"""
    print("\n" + "="*50)
    print("EXAMPLE: Ransomware Detection")
    print("="*50)
    
    # Create sample file features
    # Format: [file_size, entropy, api_calls, registry_changes, network_activity, ...]
    features = [1000, 3.5, 5, 2, 1, 0, 0, 0, 0, 0, 10, 5, 2, 1, 0, 0, 0, 0, 0, 0]
    
    payload = {
        "features": features
    }
    
    try:
        response = requests.post(
            f"{API_BASE_URL}/threat/ransomware",
            json=payload,
            timeout=TIMEOUT
        )
        result = response.json()
        
        print(f"Is Threat: {result.get('is_threat')}")
        print(f"Confidence: {result.get('confidence'):.1f}%")
        print(f"Risk Level: {result.get('risk_level')}")
        print(f"Threat Score: {result.get('threat_score'):.3f}")
        
        return result
    except Exception as e:
        print(f"Error: {str(e)}")
        return None


def example_phishing_detection():
    """Example: Phishing detection"""
    print("\n" + "="*50)
    print("EXAMPLE: Phishing Detection")
    print("="*50)
    
    # Sample phishing email
    email_text = """
    URGENT: Your account has been compromised!
    
    Click here immediately to verify your identity and secure your account.
    
    Do not delay - your account will be closed if you don't act now!
    
    Click here: http://suspicious-link.fake
    """
    
    payload = {
        "text": email_text
    }
    
    try:
        response = requests.post(
            f"{API_BASE_URL}/threat/phishing",
            json=payload,
            timeout=TIMEOUT
        )
        result = response.json()
        
        print(f"Is Phishing: {result.get('is_threat')}")
        print(f"Confidence: {result.get('confidence'):.1f}%")
        print(f"Risk Level: {result.get('risk_level')}")
        print(f"Threat Score: {result.get('threat_score'):.3f}")
        
        return result
    except Exception as e:
        print(f"Error: {str(e)}")
        return None


def example_network_anomaly_detection():
    """Example: Network anomaly detection"""
    print("\n" + "="*50)
    print("EXAMPLE: Network Anomaly Detection")
    print("="*50)
    
    # Create sample network traffic features
    # Format: [bytes_sent, bytes_received, duration, src_port, dst_port, ...]
    features = [1000, 1500, 10, 1024, 80, 1, 0, 0, 0, 0, 100, 50, 20, 5, 0, 0, 0, 0, 0, 0]
    
    payload = {
        "features": features
    }
    
    try:
        response = requests.post(
            f"{API_BASE_URL}/threat/network-anomaly",
            json=payload,
            timeout=TIMEOUT
        )
        result = response.json()
        
        print(f"Is Anomaly: {result.get('is_anomaly')}")
        print(f"Anomaly Score: {result.get('anomaly_score'):.3f}")
        print(f"Risk Level: {result.get('risk_level')}")
        
        return result
    except Exception as e:
        print(f"Error: {str(e)}")
        return None


def example_comprehensive_analysis():
    """Example: Comprehensive threat analysis"""
    print("\n" + "="*50)
    print("EXAMPLE: Comprehensive Analysis")
    print("="*50)
    
    payload = {
        "ransomware_features": [1000, 3.5, 5, 2, 1, 0, 0, 0, 0, 0, 10, 5, 2, 1, 0, 0, 0, 0, 0, 0],
        "text": "Your account needs verification. Click here now!",
        "network_features": [1000, 1500, 10, 1024, 80, 1, 0, 0, 0, 0, 100, 50, 20, 5, 0, 0, 0, 0, 0, 0]
    }
    
    try:
        response = requests.post(
            f"{API_BASE_URL}/threat/analyze-all",
            json=payload,
            timeout=TIMEOUT
        )
        result = response.json()
        
        print(f"Overall Risk: {result.get('overall_risk')}")
        print(f"Threats Detected: {', '.join(result.get('threats_detected', []))}")
        
        if result.get('analysis'):
            print("\nDetailed Analysis:")
            for threat_type, analysis in result.get('analysis', {}).items():
                print(f"  {threat_type}: {analysis}")
        
        return result
    except Exception as e:
        print(f"Error: {str(e)}")
        return None


def example_model_status():
    """Example: Get model status"""
    print("\n" + "="*50)
    print("EXAMPLE: Model Status")
    print("="*50)
    
    try:
        response = requests.get(
            f"{API_BASE_URL}/models/status",
            timeout=TIMEOUT
        )
        result = response.json()
        
        for model, status in result.items():
            if model != 'timestamp':
                print(f"{model}: {status}")
        
        return result
    except Exception as e:
        print(f"Error: {str(e)}")
        return None


def main():
    """Run all examples"""
    print("\n")
    print("╔" + "="*48 + "╗")
    print("║" + " "*10 + "CyberShield Network - API Examples" + " "*4 + "║")
    print("╚" + "="*48 + "╝")
    
    # Check API health
    if not check_api_health():
        print("\n⚠️  API is not available. Please start the backend first:")
        print("   cd backend")
        print("   python app.py")
        return
    
    # Run examples
    example_model_status()
    example_ransomware_detection()
    example_phishing_detection()
    example_network_anomaly_detection()
    example_comprehensive_analysis()
    
    print("\n" + "="*50)
    print("✅ All examples completed successfully!")
    print("="*50 + "\n")


if __name__ == "__main__":
    main()

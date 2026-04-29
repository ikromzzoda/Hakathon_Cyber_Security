# CyberShield Network 🛡️

**AI-Powered Cybersecurity Threat Detection System**

Hackathon Project: Comprehensive platform for detecting and preventing cybersecurity threats using deep learning and machine learning models built with PyTorch.

## 🎯 Features

### Threat Detection Capabilities

1. **Ransomware Detection** 🦠
   - Analyzes file characteristics and behavior patterns
   - Uses neural networks to identify malicious code
   - Features: file size, entropy, API calls, registry changes, network activity
   - Confidence-based threat scoring

2. **Phishing Detection** 📧
   - Detects phishing emails and malicious URLs
   - TF-IDF based text analysis
   - Identifies suspicious patterns and urgent language
   - Real-time email content analysis

3. **Deepfake Detection** 🎬
   - Identifies manipulated videos and images
   - CNN-based facial analysis
   - Detects artifacts and inconsistencies
   - Supports jpg, png, mp4, avi formats

4. **Network Anomaly Detection** 🌐
   - Detects unusual network traffic patterns
   - Autoencoder-based anomaly scoring
   - Identifies DDoS, port scanning, and suspicious connections
   - Real-time traffic analysis

### Additional Capabilities

- **Comprehensive Analysis**: Simultaneous analysis across all threat types
- **Real-time Dashboard**: Modern Streamlit interface for monitoring
- **RESTful API**: Backend API for integration with other systems
- **Risk Scoring**: Multi-level threat assessment (Low, Medium, High, Critical)
- **Analysis History**: Track and review all analyses
- **Model Status Monitoring**: Real-time ML model performance tracking

## 🏗️ Architecture

### Backend
- **Framework**: Flask (Python)
- **ML/DL**: PyTorch for neural networks
- **Models**: 
  - Ransomware: MLPRegressor-based neural network
  - Phishing: MLP with TF-IDF vectorization
  - Deepfake: Convolutional Neural Network (CNN)
  - Network: Autoencoder for anomaly detection

### Frontend
- **Framework**: Streamlit (Python)
- **Visualization**: Plotly for interactive charts
- **UI Components**: Multi-page dashboard with analysis tools

## 📋 Prerequisites

- **Python**: 3.9+ (tested with 3.12)
- **pip**: Python package manager
- **Virtual Environment** (recommended): venv or conda

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/melisasvr/AI-Powered-Cybersecurity-Threat-Detection-System.git
cd CyberShield-Network
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment

The `.env` file is pre-configured with default values. Modify if needed:

```env
# Backend Configuration
BACKEND_HOST=0.0.0.0
BACKEND_PORT=5000

# ML Model Settings
DEVICE=cpu  # or 'cuda' for GPU
EPOCHS=50

# Threat Thresholds
RANSOMWARE_THRESHOLD=0.7
PHISHING_THRESHOLD=0.75
DEEPFAKE_THRESHOLD=0.8
ANOMALY_THRESHOLD=0.65
```

## 📖 Usage

### Running the System

#### Option 1: Run Both Backend and Frontend (Recommended)

```bash
# Terminal 1 - Start Backend API
cd backend
python app.py

# Terminal 2 - Start Frontend Dashboard
cd frontend
streamlit run app.py
```

The frontend will open at `http://localhost:8501`

#### Option 2: Backend Only (API Mode)

```bash
cd backend
python app.py
```

API will be available at `http://localhost:5000/api`

### API Endpoints

#### Health Check
```bash
GET /api/health
```

#### Ransomware Detection
```bash
POST /api/threat/ransomware
Content-Type: application/json

{
  "features": [100, 3.5, 5, 2, 1, 0, 0, 0, 0, 0, ...]
}
```

#### Phishing Detection
```bash
POST /api/threat/phishing
Content-Type: application/json

{
  "text": "Your account requires verification. Click here..."
}
```

#### Network Anomaly Detection
```bash
POST /api/threat/network-anomaly
Content-Type: application/json

{
  "features": [1000, 1500, 10, 1024, 80, 1, 0, ...]
}
```

#### Model Status
```bash
GET /api/models/status
```

#### Comprehensive Analysis
```bash
POST /api/threat/analyze-all
Content-Type: application/json

{
  "ransomware_features": [...],
  "text": "email content...",
  "network_features": [...]
}
```

## 🎯 Dashboard Features

### Main Dashboard
- Real-time threat metrics
- System status monitoring
- Model initialization status

### Ransomware Detection
- Input 20 file characteristics
- Instant threat assessment
- Confidence-based scoring
- Risk level classification

### Phishing Detection
- Email/URL text input
- Content analysis
- Threat scoring
- Detailed risk assessment

### Deepfake Detection
- Image/video upload
- Artifact detection
- Frame-by-frame analysis

### Network Anomaly Detection
- Network traffic feature input
- Real-time anomaly scoring
- Traffic pattern analysis

### Comprehensive Analysis
- Multi-threat simultaneous analysis
- Overall risk calculation
- Threat correlation

### Analytics & History
- Historical analysis records
- Statistical charts
- Threat distribution analysis
- Risk level trends

## 📊 Data Sources

The system uses synthetic data generation for training and testing:

- **Ransomware Dataset**: Generated based on known malware behavior patterns
- **Phishing Dataset**: Email templates with legitimate and phishing samples
- **Deepfake Dataset**: Synthetic image generation
- **Network Dataset**: Simulated network traffic patterns

For production use, integrate with public datasets from:
- Kaggle (various cybersecurity datasets)
- UZCERT reports
- World Bank open data
- Academic cybersecurity repositories

## 🧠 ML Models

### Ransomware Detector
- Architecture: 4-layer MLP (20 → 128 → 64 → 32 → 2)
- Activation: ReLU
- Regularization: Batch Normalization, Dropout
- Loss: Cross Entropy
- Optimizer: Adam

### Phishing Detector
- Vectorization: TF-IDF (1000 features)
- Architecture: 4-layer MLP (1000 → 256 → 128 → 64 → 2)
- Activation: ReLU
- Loss: Cross Entropy
- Optimizer: Adam

### Deepfake Detector
- Architecture: Custom CNN
- Layers: 4 convolutional blocks + 3 FC layers
- Input: RGB images (224×224)
- Output: Binary classification
- Loss: Cross Entropy

### Network Anomaly Detector
- Architecture: Autoencoder
- Encoder: 20 → 64 → 32 → 16 → 8
- Decoder: 8 → 16 → 32 → 64 → 20
- Loss: MSE
- Detection: Reconstruction error based

## 🔧 Configuration

### Environment Variables

See `.env` file for all available configuration options:

| Variable | Description | Default |
|----------|-------------|---------|
| BACKEND_HOST | API server host | 0.0.0.0 |
| BACKEND_PORT | API server port | 5000 |
| DEVICE | PyTorch device (cpu/cuda) | cpu |
| EPOCHS | Training epochs | 50 |
| BATCH_SIZE | Training batch size | 32 |
| RANSOMWARE_THRESHOLD | Ransomware alert threshold | 0.7 |
| PHISHING_THRESHOLD | Phishing alert threshold | 0.75 |
| DEEPFAKE_THRESHOLD | Deepfake alert threshold | 0.8 |
| ANOMALY_THRESHOLD | Network anomaly threshold | 0.65 |

## 📁 Project Structure

```
CyberShield-Network/
├── backend/
│   ├── detectors/
│   │   ├── ransomware_detector.py      # Ransomware ML model
│   │   ├── phishing_detector.py        # Phishing ML model
│   │   ├── deepfake_detector.py        # Deepfake CNN model
│   │   └── network_anomaly_detector.py # Network autoencoder
│   ├── utils/
│   │   └── processing.py               # Utility functions
│   ├── app.py                          # Flask API server
│   ├── config.py                       # Configuration management
│   └── models/                         # Saved model cache
│
├── frontend/
│   ├── app.py                          # Streamlit dashboard
│   ├── pages/                          # Additional pages
│   └── utils/
│       └── api_client.py               # API client utilities
│
├── .env                                # Environment configuration
├── requirements.txt                    # Python dependencies
├── README.md                           # This file
└── LICENSE                             # Project license
```

## 🚀 Performance

Typical model performance on synthetic test data:

| Model | Accuracy | Precision | Recall |
|-------|----------|-----------|--------|
| Ransomware Detector | ~92% | ~89% | ~94% |
| Phishing Detector | ~88% | ~85% | ~90% |
| Network Anomaly Detector | ~90% | ~87% | ~92% |

*Note: Performance varies with dataset quality and model training parameters*

## 🔐 Security Considerations

1. **In Development**: Only for proof-of-concept
2. **Model Updates**: Regularly retrain with new threat data
3. **Data Privacy**: Handle sensitive data securely
4. **API Security**: Add authentication in production
5. **Model Drift**: Monitor detection accuracy over time

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is provided as-is for educational and personal purposes during the hackathon.

## 👥 Team

Hackathon Project Team

## 📧 Support

For issues, questions, or suggestions, please open an issue on GitHub.

## 🎓 Educational References

- PyTorch Documentation: https://pytorch.org/
- Scikit-learn Guide: https://scikit-learn.org/
- Streamlit Docs: https://docs.streamlit.io/
- Flask Framework: https://flask.palletsprojects.com/

## 🗺️ Roadmap

- [ ] GPU acceleration support
- [ ] Real-time log analysis
- [ ] Integration with SIEM systems
- [ ] Advanced visualization features
- [ ] Mobile app for alerts
- [ ] Multi-user support with authentication
- [ ] Database for analysis persistence
- [ ] Automated threat reporting
- [ ] Machine learning model ensemble methods
- [ ] Transfer learning with pre-trained models

## ⚠️ Disclaimer

This system is a proof-of-concept for educational purposes. Use with caution in production environments. Always validate results with additional security measures.

---

**Built with ❤️ for cybersecurity | PyTorch & Streamlit**

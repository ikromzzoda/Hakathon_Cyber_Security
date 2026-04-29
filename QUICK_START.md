# Quick Start Guide - CyberShield Network

## ⚡ 5-Minute Quick Start

### Windows

1. **Open Terminal** (PowerShell or CMD)
   ```bash
   cd "C:\Users\AI\Desktop\hakathon v2\CyberShield-Network"
   ```

2. **Run Setup** (first time only)
   ```bash
   setup.bat
   ```

3. **Start Application**
   ```bash
   start.bat
   ```

This will:
- Activate virtual environment
- Install dependencies
- Start Backend API (http://localhost:5000)
- Start Frontend Dashboard (http://localhost:8501)

### Linux / macOS

1. **Open Terminal**
   ```bash
   cd ~/Desktop/CyberShield-Network
   ```

2. **Run Setup** (first time only)
   ```bash
   chmod +x setup.sh
   ./setup.sh
   ```

3. **Start Application**
   ```bash
   chmod +x start.sh
   ./start.sh
   ```

---

## 📊 Access Points

Once running, you can access:

- **Frontend Dashboard**: http://localhost:8501
- **Backend API**: http://localhost:5000/api
- **API Health Check**: http://localhost:5000/api/health

---

## 🎯 First Steps

1. **Open Frontend Dashboard**
   - Navigate to http://localhost:8501
   - You should see "✅ Backend API Connected"

2. **Try Ransomware Detection**
   - Click "🦠 Ransomware Detection" in sidebar
   - Keep default values or modify features
   - Click "🔍 Analyze for Ransomware"
   - View results

3. **Try Phishing Detection**
   - Click "📧 Phishing Detection" in sidebar
   - Paste email text or use default
   - Click "🔍 Analyze for Phishing"

4. **Check Analytics**
   - Click "📈 Analytics & History"
   - View all your analyses and statistics

---

## 🔌 Manual Setup (If Scripts Don't Work)

### Windows
```bash
# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Terminal 1: Start Backend
cd backend
python app.py

# Terminal 2: Start Frontend
cd frontend
streamlit run app.py
```

### Linux/macOS
```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Terminal 1: Start Backend
cd backend
python app.py

# Terminal 2: Start Frontend
cd frontend
streamlit run app.py
```

---

## 🧪 Test API

Run examples to test API:
```bash
python examples.py
```

This will:
- Check API connection
- Run ransomware detection
- Run phishing detection
- Run network anomaly detection
- Run comprehensive analysis

---

## ⚙️ Configuration

Edit `.env` file to customize:

```env
# API Port
BACKEND_PORT=5000

# GPU/CPU
DEVICE=cpu

# Model Training
EPOCHS=50

# Threat Thresholds
RANSOMWARE_THRESHOLD=0.7
PHISHING_THRESHOLD=0.75
```

---

## 🆘 Troubleshooting

### API not connecting
- Ensure backend is running on port 5000
- Check firewall settings
- Verify Python version (3.9+)

### Streamlit not loading
- Clear browser cache
- Restart Streamlit: Ctrl+C and rerun
- Check port 8501 is available

### Dependencies not installing
- Update pip: `pip install --upgrade pip`
- Use Python 3.9+
- Check internet connection

### Out of memory
- Reduce BATCH_SIZE in .env
- Use smaller dataset
- Reduce EPOCHS

---

## 📚 Documentation

- **Full README**: Read [README.md](README.md)
- **API Docs**: See [API_DOCUMENTATION.py](API_DOCUMENTATION.py)
- **Project Structure**: Check [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)
- **Examples**: Run [examples.py](examples.py)

---

## 🎓 Learning Path

1. **Understand the System**
   - Read README.md
   - Check PROJECT_STRUCTURE.md

2. **Try the Dashboard**
   - Explore all analysis tools
   - Review dashboards and analytics

3. **Test the API**
   - Run examples.py
   - Try curl/Postman requests

4. **Explore the Code**
   - Check detector implementations
   - Review Streamlit dashboard code

5. **Experiment**
   - Modify .env settings
   - Change model parameters
   - Train with different data

---

## 🚀 Common Tasks

### Retrain Models
Modify EPOCHS in .env and restart backend

### Use Custom Data
Modify data generation functions in detector files

### Change Thresholds
Update threshold values in .env

### Add New Analysis Tool
Create new page in frontend/pages/

---

## 📞 Support

- Check error messages carefully
- Review logs in terminal
- Consult API_DOCUMENTATION.py
- Check README.md FAQ section

---

## ✨ Next Steps

- [ ] Explore all dashboard features
- [ ] Run API examples
- [ ] Modify configuration
- [ ] Review threat detection models
- [ ] Try with real data
- [ ] Integrate with other systems

---

**Happy Threat Hunting! 🛡️**

For questions or issues, refer to the full documentation.

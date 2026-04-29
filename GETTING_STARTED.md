# 🛡️ CyberShield Network - Getting Started

## What's Inside?

You have a complete **AI-Powered Cybersecurity Threat Detection System** with:

✅ 4 Machine Learning Models (PyTorch)
✅ REST API Backend (Flask)
✅ Interactive Dashboard (Streamlit)
✅ 4 Types of Threat Detection
✅ Complete Documentation
✅ Working Examples

---

## 🚀 Quick Start (Choose One)

### Option 1: Fastest Way (Windows)
```bash
cd C:\Users\AI\Desktop\hakathon\ v2\CyberShield-Network
setup.bat
start.bat
```

### Option 2: Fastest Way (macOS/Linux)
```bash
cd ~/Desktop/CyberShield-Network
bash setup.sh
bash start.sh
```

### Option 3: Manual (All Platforms)
```bash
# Create virtual environment using Python 3.10
# Windows (PowerShell) — requires Python 3.10 installed and available as `python3.10`:
python3.10 -m venv .venv

# Activate it
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# Windows (cmd):
.\.venv\Scripts\activate.bat
# macOS/Linux:
source .venv/bin/activate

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

## 🎯 What to Do After Starting

1. **Wait for startup** (30-60 seconds for first run)

2. **Open in browser**: http://localhost:8501

3. **You should see**:
   - ✅ "Backend API Connected" message
   - Dashboard with metrics
   - Navigation sidebar

4. **Try a threat analysis**:
   - Click "🦠 Ransomware Detection"
   - Click "🔍 Analyze for Ransomware"
   - View the results!

---

## 📊 What You Can Do

### Detect Ransomware 🦠
- Analyze file characteristics
- Get threat confidence scores
- See risk levels
- View detailed metrics

### Detect Phishing 📧
- Paste email or URL text
- Get instant analysis
- See threat indicators
- Check confidence scores

### Detect Deepfakes 🎬
- Upload image or video
- Analyze for manipulation
- Get authenticity score

### Monitor Network 🌐
- Analyze traffic patterns
- Detect anomalies
- See traffic statistics
- Check for suspicious activity

### View Analytics 📈
- See historical analyses
- View threat statistics
- Track trends over time
- Download reports

---

## 🔌 API Usage

Test API directly:

```bash
# Check if API is running
curl http://localhost:5000/api/health

# Run example tests
python examples.py
```

---

## 📚 Read Documentation

- **README.md** - Complete guide
- **QUICK_START.md** - 5-minute setup
- **API_DOCUMENTATION.py** - API reference
- **PROJECT_SUMMARY.md** - Project overview
- **MANIFEST.md** - Complete file listing

---

## ⚙️ Customize Settings

Edit `.env` file:

```env
# Change these to customize
BACKEND_PORT=5000              # API port
DEVICE=cpu                     # Use gpu for faster ML
EPOCHS=50                      # Training epochs
RANSOMWARE_THRESHOLD=0.7       # Detection threshold
PHISHING_THRESHOLD=0.75        # Detection threshold
```

Then restart the system.

---

## 🧪 Troubleshooting

### "Cannot connect to API"
- Make sure backend is running
- Check port 5000 is not blocked
- Check firewall settings

### "Streamlit not loading"
- Clear browser cache
- Try a different browser
- Restart Streamlit (Ctrl+C, rerun)

### "Dependencies won't install"
- Update pip: `pip install --upgrade pip`
- Use Python 3.9+ (check: `python --version`)
- Check internet connection
- Try: `pip install --no-cache-dir -r requirements.txt`

### "Out of memory"
- Reduce BATCH_SIZE in .env
- Close other applications
- Use smaller data

---

## 💡 Next Steps

1. **Explore the Dashboard**
   - Try each threat detection type
   - Check the analytics
   - View the history

2. **Understand the API**
   - Run `python examples.py`
   - Try manual API calls
   - Read API_DOCUMENTATION.py

3. **Review the Code**
   - Check detector implementations
   - Review ML models
   - Read comments in code

4. **Customize the System**
   - Modify thresholds in .env
   - Add your own data
   - Train new models

5. **Integrate with Others**
   - Use the REST API
   - Build custom clients
   - Combine with other tools

---

## 🎓 Project Structure

```
📦 CyberShield-Network/
├── 🎨 frontend/        → Streamlit Dashboard (http://localhost:8501)
├── 🔧 backend/         → Flask API (http://localhost:5000)
│   └── 🧠 detectors/   → ML Models (PyTorch)
├── 📚 Documentation    → README, guides, API docs
└── ⚙️ Configuration    → .env, requirements.txt
```

---

## 🏆 Key Features

### AI Models
- Ransomware Detection: Neural Network
- Phishing Detection: Text Analysis
- Deepfake Detection: Computer Vision
- Network Anomaly: Autoencoder

### Dashboard
- Real-time metrics
- Interactive charts
- Progress tracking
- Analytics & history

### API
- 7 REST endpoints
- JSON request/response
- CORS enabled
- Error handling

---

## 📞 Need Help?

1. **Check Logs** - Terminal shows error messages
2. **Read README** - Complete documentation
3. **Run Examples** - `python examples.py`
4. **Check API Docs** - Open API_DOCUMENTATION.py
5. **Review Code** - Check detector files

---

## ✨ What Makes This Special?

✅ **Complete System** - Everything works out of the box
✅ **Modern ML** - PyTorch, neural networks, autoencoders
✅ **User-Friendly** - Beautiful Streamlit dashboard
✅ **Well-Documented** - Clear guides and comments
✅ **Hackathon-Ready** - MVP fully functional
✅ **Extensible** - Easy to add new features
✅ **Production-Ready** - Clean, modular code

---

## 🚀 Ready to Go!

You have everything you need to:
- ✅ Run threat detection
- ✅ Analyze security risks
- ✅ Build custom integrations
- ✅ Present at hackathon
- ✅ Deploy to production

**Start now**:
```bash
# Windows
setup.bat && start.bat

# macOS/Linux
bash setup.sh && bash start.sh
```

Then open: **http://localhost:8501**

---

## 🎉 Got It Working?

**Great! Now you can:**

1. **Demo the Dashboard**
   - Show it to judges
   - Demonstrate threat detection
   - Explain the models

2. **Use the API**
   - Integrate with other tools
   - Build custom clients
   - Automate threat analysis

3. **Customize**
   - Modify thresholds
   - Add new threats
   - Train with real data

4. **Present**
   - Explain the architecture
   - Show the ML models
   - Demonstrate results

---

## 📞 Questions?

Check these in order:
1. QUICK_START.md - 5-minute setup guide
2. README.md - Full documentation
3. examples.py - Working examples
4. API_DOCUMENTATION.py - API reference
5. Code comments - In source files

---

**Enjoy exploring CyberShield Network! 🛡️🚀**

*If you found this helpful, credit the developers in your presentation!*

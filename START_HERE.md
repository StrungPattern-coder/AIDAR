# 🚀 GETTING STARTED - READ THIS FIRST!

Welcome to AIDAR! This guide will get you running in **5 minutes**.

## 📦 What You Have

A complete emergency reporting system with:
- 🔥 AI-powered incident classification
- 🗺️ Real-time map dashboard
- 📱 No-login citizen reporting
- 🤖 Automatic severity detection
- 📊 Smart clustering and analytics

## ⚡ Quick Start (Choose One)

### Option 1: Automated Setup (Recommended)
```bash
./setup.sh
```
Then follow the on-screen instructions.

### Option 2: Manual Setup
See [QUICKSTART.md](QUICKSTART.md) for step-by-step instructions.

### Option 3: Docker
```bash
docker-compose up -d
```

## 🎯 Your First Steps

1. **Start the Backend** (Terminal 1):
   ```bash
   cd backend
   source venv/bin/activate  # Windows: venv\Scripts\activate
   python app.py
   ```
   
   ✅ You should see: "API available at: http://localhost:5000"

2. **Start the Frontend** (Terminal 2):
   ```bash
   cd frontend
   npm start
   ```
   
   ✅ Browser opens to: http://localhost:3000

3. **Test the System**:
   - Click "Report Emergency"
   - Type: "Building fire at Main Street"
   - Click "Submit Report"
   - Watch AI classify it as "Fire" with "High" severity!
   - Click "Dashboard" to see it on the map

## 📚 Important Files

| File | Purpose |
|------|---------|
| **QUICKSTART.md** | Detailed setup guide |
| **README.md** | Full documentation |
| **API_DOCUMENTATION.md** | API reference |
| **DEPLOYMENT.md** | Deploy to production |
| **CHECKLIST.md** | Verify everything works |
| **PROJECT_SUMMARY.md** | Complete overview |

## 🆘 Having Issues?

### Backend won't start?
```bash
cd backend
pip install -r requirements.txt
python init_db.py --seed
```

### Frontend won't start?
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### Still stuck?
1. Check [QUICKSTART.md](QUICKSTART.md) → Common Issues
2. Run `./test_api.sh` to test the backend
3. Look at [CHECKLIST.md](CHECKLIST.md)

## 🎮 Try These Test Cases

Once running, test the AI with these descriptions:

| Description | Expected Classification | Severity |
|-------------|------------------------|----------|
| "Building fire spreading fast!" | Fire | High |
| "Street flooding, water rising" | Flood | High |
| "Person injured, bleeding badly" | Medical | High |
| "Car accident, minor damage" | Accident | Low |
| "Building collapsed, people trapped" | Collapse | High |

## 📁 Project Structure

```
AIDAR/
├── backend/          ← Flask API + AI
│   ├── ai/          ← Classification, severity, etc.
│   ├── routes/      ← API endpoints
│   └── app.py       ← Start here
├── frontend/        ← React UI
│   └── src/
│       ├── components/  ← ReportForm, Dashboard
│       └── services/    ← API client
└── docs/            ← This and other .md files
```

## 🔑 Key Features

✅ **No Login Required** - Citizens report instantly
✅ **AI Classification** - Auto-categorizes incidents
✅ **Smart Severity** - Detects urgency automatically
✅ **GPS Location** - Auto-captures coordinates
✅ **Real-Time Map** - See all incidents visually
✅ **Hotspot Detection** - Clusters nearby incidents
✅ **Status Tracking** - Manage response workflow

## 🌐 URLs After Setup

- **Frontend (Citizens)**: http://localhost:3000
- **Backend API**: http://localhost:5000
- **API Health**: http://localhost:5000/health
- **API Docs**: See API_DOCUMENTATION.md

## 🚀 Deployment

Ready for production? See [DEPLOYMENT.md](DEPLOYMENT.md) for:
- Docker deployment
- Render (free tier)
- Railway
- VPS/Cloud setup

## 💡 Next Steps

After you get it running:

1. **Explore the Code**:
   - Check `backend/ai/classify.py` to see AI logic
   - Look at `frontend/src/components/Dashboard.js` for the map
   - Read the comments - everything is documented!

2. **Try the Dashboard**:
   - View incidents on map
   - Filter by status/category/severity
   - Update incident status
   - See hotspot clusters

3. **Test the API**:
   ```bash
   ./test_api.sh
   ```

4. **Read the Docs**:
   - Start with [README.md](README.md)
   - Check [API_DOCUMENTATION.md](API_DOCUMENTATION.md)
   - Review [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)

## 🎓 Learning Resources

**Understand the AI**:
- `backend/ai/classify.py` - Keyword classification
- `backend/ai/severity.py` - Urgency scoring
- `backend/ai/summarize.py` - Text summarization
- `backend/ai/cluster.py` - Geographic clustering

**Understand the API**:
- `backend/routes/report.py` - Incident submission
- `backend/routes/dashboard.py` - Data retrieval
- `backend/models.py` - Database schema

**Understand the UI**:
- `frontend/src/components/ReportForm.js` - Citizen view
- `frontend/src/components/Dashboard.js` - Official view
- `frontend/src/services/api.js` - Backend integration

## ✨ Pro Tips

1. **Sample Data**: Run `python init_db.py --seed` for test incidents
2. **API Testing**: Use `./test_api.sh` to verify all endpoints
3. **Hot Reload**: Both backend and frontend auto-reload on changes
4. **Debug Mode**: Check terminal output for AI classification results
5. **Map Center**: Edit `.env` files to change default map location

## 🎯 Success Checklist

- [ ] Backend running at http://localhost:5000
- [ ] Frontend running at http://localhost:3000
- [ ] Can submit a report
- [ ] AI classifies it correctly
- [ ] See it on dashboard map
- [ ] Can filter incidents
- [ ] Can update status

**All checked?** You're ready! 🎉

## 🤝 Contributing

Want to enhance AIDAR?

**Easy wins**:
- Add more AI keywords to classification
- Improve UI styling
- Add more sample data
- Write tests

**Medium tasks**:
- Add SMS notifications
- Implement authentication
- Add email alerts
- Improve AI accuracy

**Big projects**:
- Mobile app
- Advanced analytics
- Real-time WebSockets
- ML model training

## 📞 Support

- 📖 Full docs: [README.md](README.md)
- ⚡ Quick setup: [QUICKSTART.md](QUICKSTART.md)
- 🔌 API guide: [API_DOCUMENTATION.md](API_DOCUMENTATION.md)
- 🚀 Deploy: [DEPLOYMENT.md](DEPLOYMENT.md)
- ✅ Verify: [CHECKLIST.md](CHECKLIST.md)

---

## 🎊 Ready to Save Lives!

**Your emergency reporting system is ready to go.**

Run `./setup.sh` now and start testing!

Questions? Check the docs above. Everything is documented and commented.

**Built with ❤️ for emergency response teams worldwide.**

---

**Time to launch:** 5 minutes  
**Difficulty:** Easy  
**Prerequisites:** Python + Node.js  
**Status:** Production Ready ✅

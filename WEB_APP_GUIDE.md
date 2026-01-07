# 🌐 Research Planner - Web Application Guide

## 📱 Access from Anywhere!

Aplikasi web-based yang bisa diakses dari:
- 💻 Laptop/Desktop (Windows, Mac, Linux)
- 📱 Smartphone (Android, iOS)
- 📟 Tablet
- 🌍 Any device dengan web browser

---

## 🚀 Quick Start (5 Menit)

### Step 1: Install Dependencies
```bash
pip install -r requirements_web.txt
```

### Step 2: Run Application
```bash
python app.py
```

### Step 3: Access
**From same computer:**
- Open browser: `http://127.0.0.1:5000`

**From other devices (same WiFi):**
- Open browser: `http://[your-ip]:5000`
- Example: `http://192.168.1.100:5000`

**Default Login:**
- Username: `admin`
- Password: `admin123`

---

## 📋 Features

### ✅ **All Features dari Desktop Version:**
- 📊 Dashboard dengan real-time statistics
- 📝 Task management (Add/Edit/Delete)
- 🔬 Equipment-based view
- 📁 Project-based view
- 📅 Calendar view
- ⚙️ Project & Equipment management
- 📤 Export to CSV

### ➕ **Web-Exclusive Features:**
- 🔐 Multi-user support dengan login
- 🌐 Access dari device apapun
- 📱 Mobile responsive design
- 🔄 Real-time sync (shared database)
- 👥 Team collaboration ready

---

## 🖥️ Running the Application

### Option 1: Local Development (Easiest)

```bash
# Install dependencies
pip install -r requirements_web.txt

# Run application
python app.py
```

Application will run on:
- Local: `http://127.0.0.1:5000`
- Network: `http://[your-ip]:5000`

Find your IP address:
```bash
# Windows
ipconfig

# Linux/Mac
ifconfig  # or: ip addr show
```

### Option 2: Production Deployment

For production use, deploy using:
1. **Heroku** (Free tier available)
2. **PythonAnywhere** (Free tier available)
3. **Railway** (Free tier available)
4. **Render** (Free tier available)
5. **VPS** (DigitalOcean, AWS, etc.)

See deployment sections below.

---

## 📡 Accessing from Other Devices

### Same WiFi Network (LAN)

**Steps:**
1. Find your computer's IP address
2. Make sure firewall allows port 5000
3. From other device, open browser
4. Go to: `http://[your-ip]:5000`

**Example:**
- Computer IP: `192.168.1.100`
- From phone: Open browser → `http://192.168.1.100:5000`

**Firewall Settings:**

Windows:
```bash
# Allow port 5000
netsh advfirewall firewall add rule name="Flask App" dir=in action=allow protocol=TCP localport=5000
```

Linux:
```bash
# Allow port 5000
sudo ufw allow 5000
```

### Internet Access (Public)

To access from anywhere (not just local network), you need:

**Option A: Ngrok (Easiest for testing)**
```bash
# Install ngrok: https://ngrok.com/download
ngrok http 5000
```
You'll get a public URL like: `https://abc123.ngrok.io`

**Option B: Deploy to Cloud**
See deployment sections below for permanent solutions.

---

## 🚀 Deployment Options

### 1. Heroku (Free Tier)

**Prerequisites:**
- Heroku account (free)
- Git installed

**Steps:**

1. **Create files:**

`Procfile`:
```
web: gunicorn app:app
```

`runtime.txt`:
```
python-3.11.0
```

Update `requirements_web.txt`:
```
Flask==3.0.0
Flask-Login==0.6.3
Werkzeug==3.0.1
gunicorn==21.2.0
```

2. **Deploy:**
```bash
# Login to Heroku
heroku login

# Create app
heroku create your-app-name

# Deploy
git init
git add .
git commit -m "Initial commit"
git push heroku master

# Open app
heroku open
```

**Your app URL:** `https://your-app-name.herokuapp.com`

---

### 2. PythonAnywhere (Free Tier)

**Steps:**

1. Sign up at https://www.pythonanywhere.com (free tier)
2. Upload your files
3. Create web app (Flask)
4. Configure WSGI file
5. Set working directory
6. Reload web app

**Your app URL:** `https://yourusername.pythonanywhere.com`

**Detailed Guide:**
https://help.pythonanywhere.com/pages/Flask/

---

### 3. Railway (Free Tier)

**Steps:**

1. Sign up at https://railway.app
2. Create new project from GitHub
3. Add PostgreSQL database (optional, for production)
4. Deploy automatically
5. Get your URL

**Your app URL:** `https://your-app.up.railway.app`

---

### 4. Render (Free Tier)

**Steps:**

1. Sign up at https://render.com
2. Create new Web Service
3. Connect GitHub repository
4. Select Python
5. Set build command: `pip install -r requirements_web.txt`
6. Set start command: `gunicorn app:app`
7. Deploy

**Your app URL:** `https://your-app.onrender.com`

---

### 5. VPS / Self-Hosted

For full control, deploy on your own server.

**Using DigitalOcean Droplet ($5/month):**

```bash
# Connect to server
ssh root@your-server-ip

# Install Python
apt update
apt install python3 python3-pip nginx

# Upload files
# or: git clone your-repository

# Install dependencies
pip3 install -r requirements_web.txt
pip3 install gunicorn

# Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# Setup Nginx reverse proxy (optional but recommended)
# Setup systemd service for auto-start
```

---

## 📱 Mobile Access

### Responsive Design
Aplikasi sudah fully responsive:
- ✅ Mobile-friendly navigation
- ✅ Touch-optimized buttons
- ✅ Readable on small screens
- ✅ Adaptive layout

### Adding to Home Screen

**iOS (iPhone/iPad):**
1. Open in Safari
2. Tap share button
3. "Add to Home Screen"
4. Now acts like native app!

**Android:**
1. Open in Chrome
2. Tap menu (3 dots)
3. "Add to Home screen"
4. Now accessible like app!

---

## 🔐 Security Configuration

### Change Default Credentials

**Important:** Change default password immediately!

**Method 1: In app**
- Login as admin
- Go to user settings (future feature)

**Method 2: Database**
```python
from werkzeug.security import generate_password_hash
import sqlite3

conn = sqlite3.connect('research_planner_web.db')
password_hash = generate_password_hash('your-new-password')
conn.execute('UPDATE users SET password_hash = ? WHERE username = "admin"', (password_hash,))
conn.commit()
conn.close()
```

### Change Secret Key

In `app.py`, change:
```python
app.config['SECRET_KEY'] = 'your-secret-key-change-this-in-production'
```

To something random and secure:
```python
import secrets
print(secrets.token_hex(32))
# Use the output as your SECRET_KEY
```

### Production Security Checklist

- [ ] Change default admin password
- [ ] Change SECRET_KEY
- [ ] Use HTTPS (automatic on Heroku/Railway/Render)
- [ ] Enable CSRF protection
- [ ] Add rate limiting
- [ ] Setup database backups
- [ ] Use environment variables for secrets

---

## 💾 Database

### Location
`research_planner_web.db` (SQLite)

### Backup
```bash
# Backup
cp research_planner_web.db backup_$(date +%Y%m%d).db

# Restore
cp backup_20260107.db research_planner_web.db
```

### Migration to PostgreSQL (Production)

For production with multiple users:
```python
# Install PostgreSQL adapter
pip install psycopg2-binary

# Update app.py
app.config['DATABASE'] = os.getenv('DATABASE_URL', 'sqlite:///research_planner_web.db')
```

---

## 👥 Multi-User Setup

### Creating New Users

**Method 1: Registration page**
- Go to `/register`
- Fill in username, email, password
- Login

**Method 2: Admin creates users (future feature)**

**Method 3: Direct database**
```python
from werkzeug.security import generate_password_hash
import sqlite3

conn = sqlite3.connect('research_planner_web.db')
password_hash = generate_password_hash('user-password')
conn.execute('''
    INSERT INTO users (username, email, password_hash)
    VALUES (?, ?, ?)
''', ('newuser', 'user@lab.com', password_hash))
conn.commit()
conn.close()
```

### Data Privacy
- Each user's tasks are separate
- Users only see their own data
- Projects and equipment can be shared (future feature)

---

## 🌟 Usage Tips

### Daily Workflow

**Morning:**
1. Access dari HP saat sarapan
2. Check dashboard
3. Review tasks due today
4. Update priorities

**During Work:**
1. Access dari lab computer
2. Update task status real-time
3. Add notes dari HP
4. Check equipment availability

**Evening:**
1. Review from laptop
2. Mark completed tasks
3. Plan tomorrow
4. Export data if needed

### Team Collaboration

**Scenario 1: Lab Team**
- Everyone uses same deployment
- Each person has account
- Share equipment booking via Equipment View
- Project coordinator checks Project View

**Scenario 2: Solo Researcher + Advisor**
- Deploy on Heroku/Railway (always accessible)
- Student tracks daily tasks
- Advisor checks progress remotely
- Export reports for meetings

---

## 🔧 Troubleshooting

### Can't access from other device

**Check:**
1. Both devices on same WiFi?
2. Correct IP address?
3. Port 5000 not blocked by firewall?
4. App running on `0.0.0.0`, not `127.0.0.1`?

**Solution:**
```python
# In app.py, make sure:
app.run(host='0.0.0.0', port=5000, debug=True)
# Not: app.run() or app.run(host='127.0.0.1')
```

### Database locked error

**Cause:** Multiple write operations at same time

**Solution:**
- Use PostgreSQL for production
- Or add timeout:
```python
conn = sqlite3.connect('database.db', timeout=10)
```

### App crashes on startup

**Check:**
1. Dependencies installed?
   ```bash
   pip install -r requirements_web.txt
   ```
2. Port 5000 already in use?
   ```bash
   # Change port in app.py
   app.run(host='0.0.0.0', port=5001)
   ```

### Slow performance

**Solutions:**
- Deploy to proper server (not just laptop)
- Use Gunicorn instead of Flask dev server
- Add caching
- Optimize database queries
- Use PostgreSQL instead of SQLite

---

## 📊 Comparison: Desktop vs Web

| Feature | Desktop (tkinter) | Web (Flask) |
|---------|------------------|-------------|
| **Access** | Single computer only | Any device, anywhere |
| **Installation** | Build .exe required | Browser only |
| **Multi-user** | ❌ No | ✅ Yes |
| **Mobile** | ❌ No | ✅ Yes |
| **Database** | Local SQLite | Local or Cloud |
| **Updates** | Rebuild & redistribute | Deploy once |
| **Internet** | Not required | Optional |
| **Performance** | Fast (native) | Fast (network dependent) |
| **Best for** | Personal desktop use | Team/remote access |

---

## 🎯 Recommended Setup

### For Personal Use (Solo)
**Option A: Local Network**
- Run on laptop
- Access from laptop & phone (same WiFi)
- Data stays local
- No internet needed

**Option B: Cloud Deploy**
- Deploy to Railway/Render (free)
- Access from anywhere
- Data in cloud
- Always available

### For Team Use (Lab)
**Option A: Lab Server**
- Run on dedicated lab computer/server
- Everyone accesses via browser
- Fast (local network)
- Data stays in lab

**Option B: Cloud Deploy**
- Deploy to Heroku/Railway (paid for team)
- Team accesses from anywhere
- Reliable uptime
- Professional

---

## 💡 Quick Commands Reference

### Start Server
```bash
python app.py
```

### Access URLs
```
Local:    http://127.0.0.1:5000
Network:  http://[your-ip]:5000
```

### Get Your IP
```bash
# Windows
ipconfig

# Linux/Mac
hostname -I
```

### Check if Port is Open
```bash
# Windows
netstat -an | find "5000"

# Linux/Mac
netstat -an | grep 5000
```

### Kill Process on Port 5000
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID [PID] /F

# Linux/Mac
lsof -ti:5000 | xargs kill -9
```

---

## 📚 Additional Resources

**Flask Documentation:**
https://flask.palletsprojects.com/

**Deployment Tutorials:**
- Heroku: https://devcenter.heroku.com/articles/getting-started-with-python
- PythonAnywhere: https://help.pythonanywhere.com/pages/Flask/
- Railway: https://docs.railway.app/
- Render: https://render.com/docs/deploy-flask

**Bootstrap (UI Framework):**
https://getbootstrap.com/docs/5.3/

---

## ✅ Setup Checklist

### Initial Setup
- [ ] Install Python 3.7+
- [ ] Install dependencies: `pip install -r requirements_web.txt`
- [ ] Run app: `python app.py`
- [ ] Access in browser: `http://127.0.0.1:5000`
- [ ] Login with admin/admin123
- [ ] Change default password

### Network Access
- [ ] Find your IP address
- [ ] Configure firewall
- [ ] Test from another device
- [ ] Bookmark URL on all devices

### Cloud Deployment (Optional)
- [ ] Choose platform (Heroku/Railway/Render)
- [ ] Create account
- [ ] Deploy application
- [ ] Test from internet
- [ ] Share URL with team

### Security
- [ ] Change default admin password
- [ ] Change SECRET_KEY in app.py
- [ ] Enable HTTPS (automatic on cloud platforms)
- [ ] Setup database backups
- [ ] Create user accounts for team

---

**Your Research Planner is now accessible from anywhere! 🎉**

**Questions or issues?** Check troubleshooting section or deployment documentation for your chosen platform.

**Happy researching from any device! 🔬📱💻**

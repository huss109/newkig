# 🚀 دليل النشر على GitHub + Live Demo

## **1. GitHub CLI Installation (Windows)**
```
winget install --id GitHub.cli
gh auth login
```

## **2. إنشاء GitHub Repo**
```
git init
git add .
git commit -m "Initial radar CNN + Django app"
gh repo create radar-activity-detector --public --push --source=. --remote=origin
```

## **3. Railway/Render Deployment**
```
# Railway (Free)
npm create railway-app@latest
railway login
railway link
git push railway main

# Render (Free)
render.com → New Web Service → Connect GitHub repo
```

## **4. Docker Deployment**
```
docker build -t radar-api .
docker run -p 8000:8000 radar-api
```

## **5. Live URLs بعد النشر:**
```
Web App: https://your-app.railway.app/
API: https://your-app.railway.app/predict/
Admin: https://your-app.railway.app/admin/
```

## **6. Environment Variables**
```
SECRET_KEY=your-secret-key
DEBUG=False
MODEL_PATH=radar_cnn_model.h5
```

**انسخ هذا الدليل وشغّله - سينتشر في 5 دقائق!** 🎉

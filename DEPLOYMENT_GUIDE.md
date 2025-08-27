# Bot Hosting Deployment Guide

This guide will help you deploy your WhatsApp Automation Flask application on various bot hosting platforms.

## 📋 Pre-Deployment Checklist

✅ All files are ready in the project directory  
✅ `requirements.txt` contains all dependencies  
✅ `Procfile` specifies the web process  
✅ `runtime.txt` specifies Python version  
✅ Application tested locally  

## 🚀 Deployment Options

### 1. Heroku Deployment

#### Method A: Heroku CLI
```bash
# Install Heroku CLI first
heroku login
heroku create your-app-name
git init
git add .
git commit -m "Initial commit"
heroku git:remote -a your-app-name
git push heroku main
```

#### Method B: GitHub Integration
1. Push code to GitHub repository
2. Go to Heroku Dashboard
3. Create new app
4. Connect to GitHub repository
5. Enable automatic deploys

### 2. Railway Deployment

1. Go to [Railway.app](https://railway.app)
2. Sign in with GitHub
3. Click "New Project" → "Deploy from GitHub repo"
4. Select your repository
5. Railway will automatically detect Flask app
6. Deploy!

### 3. Render Deployment

1. Go to [Render.com](https://render.com)
2. Sign in with GitHub
3. Click "New" → "Web Service"
4. Connect your repository
5. Configure:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python src/main.py`
   - **Environment**: Python 3
6. Deploy!

### 4. PythonAnywhere Deployment

1. Upload files to PythonAnywhere
2. Create a new web app
3. Configure WSGI file:
```python
import sys
import os

# Add your project directory to sys.path
project_home = '/home/yourusername/whatsapp_automation'
if project_home not in sys.path:
    sys.path = [project_home] + sys.path

# Import your Flask app
from src.main import app as application
```

### 5. Vercel Deployment

1. Install Vercel CLI: `npm i -g vercel`
2. Create `vercel.json`:
```json
{
  "version": 2,
  "builds": [
    {
      "src": "src/main.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "src/main.py"
    }
  ]
}
```
3. Run: `vercel --prod`

## 🔧 Environment Variables

Set these environment variables on your hosting platform:

- `SECRET_KEY`: A secure random string for Flask sessions
- `PORT`: Port number (usually auto-set by hosting platform)

## 📁 Required Files Summary

Your project should contain these files for successful deployment:

```
whatsapp_automation/
├── src/
│   ├── main.py              # Flask app entry point
│   ├── static/index.html    # Frontend interface
│   └── routes/whatsapp.py   # API routes
├── requirements.txt         # Python dependencies
├── Procfile                # Process definition
├── runtime.txt             # Python version
├── app.json                # App metadata
├── .gitignore              # Git ignore rules
└── README.md               # Documentation
```

## 🔍 Troubleshooting

### Common Issues:

1. **Port Binding Error**
   - Ensure your app listens on `0.0.0.0` and uses `PORT` environment variable
   - Current code: `app.run(host='0.0.0.0', port=5000, debug=True)`

2. **Module Import Errors**
   - Check that all imports use absolute paths
   - Verify `requirements.txt` includes all dependencies

3. **File Upload Issues**
   - Ensure upload directory exists and has write permissions
   - Check file size limits on hosting platform

4. **CORS Issues**
   - Flask-CORS is already configured for all origins
   - Verify API endpoints are accessible

### Testing Deployment:

1. Check if app starts: Look for "Running on..." in logs
2. Test homepage: Visit your app URL
3. Test API: Try uploading a file and starting automation
4. Check logs: Monitor for any errors

## 🛡️ Security Considerations

For production deployment:

1. **Change Secret Key**: Use a secure random string
2. **Disable Debug Mode**: Set `debug=False` in production
3. **Add Rate Limiting**: Implement request rate limiting
4. **Input Validation**: Add proper input sanitization
5. **File Upload Security**: Validate file types and sizes
6. **Environment Variables**: Store sensitive data in env vars

## 📞 Support

If you encounter issues:

1. Check hosting platform documentation
2. Review application logs
3. Verify all required files are present
4. Test locally first to isolate issues

## 🎯 Quick Deploy Commands

### For Git-based deployment:
```bash
git init
git add .
git commit -m "WhatsApp Automation App"
git remote add origin <your-repo-url>
git push -u origin main
```

### For Heroku:
```bash
heroku create your-app-name
git push heroku main
heroku open
```

Your WhatsApp Automation tool is now ready for deployment! 🚀


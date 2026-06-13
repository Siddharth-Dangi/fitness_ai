# Deployment Guide - AI Health & Fitness Plan Generator

This guide will help you deploy your Streamlit app to the cloud.

## Recommended: Streamlit Cloud (Free & Easiest)

Streamlit Cloud is the official hosting platform for Streamlit apps and is completely free!

### Prerequisites
- GitHub account (required for Streamlit Cloud)
- Your code pushed to a GitHub repository

### Step-by-Step Deployment

#### 1. Push Your Code to GitHub

```bash
# Initialize git repository (if not already done)
cd /Users/siddharth/Downloads/fitness_ai
git init

# Add all files
git add .

# Commit changes
git commit -m "Initial commit: AI Health & Fitness Plan Generator"

# Add your GitHub repository as remote
git remote add origin https://github.com/YOUR_USERNAME/fitness_ai.git

# Push to GitHub
git branch -M main
git push -u origin main
```

#### 2. Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with your GitHub account
3. Click **"New app"** button
4. Select your repository and branch
5. Set the Main file path to `fitness.py`
6. Click **"Deploy"**

That's it! Your app will be live in a few minutes.

#### 3. Configure Environment Variables

After deployment, add your API key securely:

1. Go to your app settings (gear icon)
2. Click **"Secrets"**
3. Add your environment variables in the format:
```
GOOGLE_API_KEY=your_actual_api_key_here
```

### Alternative: Other Deployment Options

#### Option 2: Railway (Simple & Fast)
1. Go to [railway.app](https://railway.app)
2. Connect your GitHub account
3. Create new project from GitHub repo
4. Add environment variables in project settings
5. Deploy!

#### Option 3: Render
1. Go to [render.com](https://render.com)
2. Connect GitHub account
3. Create new "Web Service"
4. Select your repository
5. Set start command: `streamlit run fitness.py`
6. Add environment variables
7. Deploy!

#### Option 4: Heroku (Paid option)
1. Install Heroku CLI
2. Create `Procfile` in root directory:
```
web: streamlit run fitness.py
```
3. Deploy:
```bash
heroku login
heroku create your-app-name
git push heroku main
```

## Production Checklist

Before deploying, ensure:

- ✅ `requirements.txt` is up to date
- ✅ `.env` is in `.gitignore` (never commit secrets)
- ✅ `.streamlit/config.toml` is configured
- ✅ Test the app locally with `streamlit run fitness.py`
- ✅ All dependencies are listed in `requirements.txt`
- ✅ Code is pushed to GitHub

## Verify Deployment

After deployment:
1. Users should be able to access your app via the provided URL
2. API key can be entered through the sidebar
3. All features (meal plan, workout plan, combined plan) work correctly

## Troubleshooting

**Issue: "ModuleNotFoundError"**
- Solution: Ensure all imports are in `requirements.txt`

**Issue: "GOOGLE_API_KEY not found"**
- Solution: Add the API key in the app's Secrets section (for Streamlit Cloud) or environment variables

**Issue: App is slow**
- Solution: Streamlit Cloud free tier may be slower. Consider upgrading or using Railway/Render

## Support

- Streamlit Docs: https://docs.streamlit.io
- Streamlit Cloud: https://share.streamlit.io
- GitHub Pages: https://pages.github.com

---

**Your app is ready to deploy! Choose Streamlit Cloud for the easiest experience.**

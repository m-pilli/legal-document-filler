# 🚀 Deployment Guide

This guide will help you deploy the Legal Document Filler app to GitHub and Vercel.

## 📋 Prerequisites

- [Git](https://git-scm.com/downloads) installed on your computer
- A [GitHub](https://github.com) account
- A [Vercel](https://vercel.com) account (free - you can sign up with GitHub)

---

## Step 1: Upload to GitHub

### 1.1 Create a GitHub Repository

1. Go to [GitHub](https://github.com)
2. Click the **"+"** button in the top right
3. Select **"New repository"**
4. Enter a repository name (e.g., `legal-document-filler`)
5. Choose **Public** or **Private**
6. **DO NOT** check "Initialize with README" (we already have files)
7. Click **"Create repository"**

### 1.2 Push Your Code to GitHub

Open PowerShell in your project folder and run:

```powershell
# Initialize git repository
git init

# Add all files
git add .

# Commit your files
git commit -m "Initial commit: Legal Document Filler with pastel colors"

# Add your GitHub repository as remote (replace with YOUR repository URL)
git remote add origin https://github.com/YOUR-USERNAME/legal-document-filler.git

# Push to GitHub
git branch -M main
git push -u origin main
```

**Replace** `YOUR-USERNAME` with your actual GitHub username!

✅ Your code is now on GitHub!

---

## Step 2: Deploy to Vercel

### 2.1 Sign Up / Log In to Vercel

1. Go to [vercel.com](https://vercel.com)
2. Click **"Sign Up"** (or **"Log In"** if you have an account)
3. Sign up with your **GitHub** account (recommended)
4. Authorize Vercel to access your GitHub repositories

### 2.2 Import Your Project

1. On your Vercel dashboard, click **"Add New..."** → **"Project"**
2. You'll see a list of your GitHub repositories
3. Find **`legal-document-filler`** (or whatever you named it)
4. Click **"Import"**

### 2.3 Configure and Deploy

1. Vercel will auto-detect your project settings from `vercel.json`
2. **Project Name**: Keep the default or change it
3. **Framework Preset**: Should auto-detect "Other"
4. **Root Directory**: Leave as `./`
5. **Build Settings**: Vercel will use the `vercel.json` configuration
6. Click **"Deploy"**

### 2.4 Wait for Deployment

- Vercel will build and deploy your app (takes 1-3 minutes)
- You'll see a progress screen
- Once complete, you'll see 🎉 **"Congratulations!"**

### 2.5 Visit Your Live App!

Your app will be live at:
```
https://your-project-name.vercel.app
```

You can also set up a custom domain if you want!

---

## 🎨 Your App Features

✅ Beautiful pastel color scheme (mint green & peach)  
✅ Upload .docx templates  
✅ Auto-detect placeholders  
✅ Fill forms and generate documents  
✅ Download completed .docx files  

---

## 🔄 Updating Your App

Whenever you make changes to your code:

```powershell
# Add changed files
git add .

# Commit changes
git commit -m "Description of your changes"

# Push to GitHub
git push
```

**Vercel will automatically redeploy** when you push to GitHub! 🚀

---

## ⚠️ Important Notes

### File Uploads on Vercel

Vercel is a **serverless platform**, which means:
- File uploads to the server are **temporary**
- The `uploads/` folder is cleared after each request
- This is fine for this app since files are processed immediately

### Alternative: Use Heroku for Persistent Storage

If you need persistent file storage, consider deploying to Heroku instead:

```bash
# Install Heroku CLI, then:
heroku login
heroku create your-app-name
git push heroku main
```

---

## 🆘 Troubleshooting

### Problem: "git: command not found"
**Solution**: Install Git from [git-scm.com](https://git-scm.com/downloads)

### Problem: Vercel deployment fails
**Solution**: Check that:
- `vercel.json` exists in your project root
- `requirements.txt` has all dependencies
- `app.py` is in the root folder

### Problem: App works locally but not on Vercel
**Solution**: Check Vercel logs:
- Go to your project on Vercel
- Click on the deployment
- Click "View Function Logs"

---

## 📞 Need Help?

- [Vercel Documentation](https://vercel.com/docs)
- [GitHub Documentation](https://docs.github.com)
- [Flask Documentation](https://flask.palletsprojects.com)

---

**Happy Deploying! 🎉**


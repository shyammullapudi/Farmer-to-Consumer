# 🚀 ENABLE GOOGLE SIGN-IN - 5 SIMPLE STEPS

Your page looks perfect! The Google button is there and working. 
You just see "Google Sign-In is not configured" because we need to add Google credentials.

## Follow These 5 Steps:

### ✅ Step 1: Install Google Library (30 seconds)

Open PowerShell in your project folder and run:
```bash
pip install google-auth google-auth-oauthlib google-auth-httplib2 requests
```

### ✅ Step 2: Go to Google Cloud Console (1 minute)

1. Open: **https://console.cloud.google.com/**
2. Sign in with: **charanneerukonda1@gmail.com**

### ✅ Step 3: Create Project (1 minute)

1. Click **"Select a project"** (top left, next to Google Cloud logo)
2. Click **"NEW PROJECT"**
3. Project name: **FTC Marketplace**
4. Click **"CREATE"**
5. Wait a few seconds for it to be created

### ✅ Step 4: Set Up OAuth (2 minutes)

1. **Configure Consent Screen:**
   - Go to: **APIs & Services** → **OAuth consent screen** (left sidebar)
   - User Type: Select **"External"**
   - Click **"CREATE"**
   
   Fill in:
   - App name: **FTC - Farmer to Consumer**
   - User support email: **charanneerukonda1@gmail.com**
   - Developer contact: **charanneerukonda1@gmail.com**
   - Click **"SAVE AND CONTINUE"** (3 times - skip all other steps)
   - Click **"BACK TO DASHBOARD"**

2. **Create Credentials:**
   - Go to: **APIs & Services** → **Credentials** (left sidebar)
   - Click **"+ CREATE CREDENTIALS"** (top)
   - Select **"OAuth client ID"**
   
   Fill in:
   - Application type: **Web application**
   - Name: **FTC Web Client**
   
   **Authorized JavaScript origins** (click + ADD URI):
   ```
   http://localhost:8000
   ```
   Click **+ ADD URI** again:
   ```
   http://127.0.0.1:8000
   ```
   
   **Authorized redirect URIs** (click + ADD URI):
   ```
   http://localhost:8000/users/google/callback/
   ```
   Click **+ ADD URI** again:
   ```
   http://127.0.0.1:8000/users/google/callback/
   ```
   
   - Click **"CREATE"**

3. **Copy Your Credentials:**
   - A popup will appear with your **Client ID** and **Client Secret**
   - Click the **COPY** icon next to each one
   - Keep this window open!

### ✅ Step 5: Add to Django Settings (1 minute)

1. Open: **`FTC/settings.py`** (in VS Code)

2. Find these lines (near the bottom):
   ```python
   GOOGLE_OAUTH_CLIENT_ID = 'your-client-id-here.apps.googleusercontent.com'
   GOOGLE_OAUTH_CLIENT_SECRET = 'your-client-secret-here'
   ```

3. Replace with your actual credentials (paste what you copied):
   ```python
   GOOGLE_OAUTH_CLIENT_ID = '123456789-abc.apps.googleusercontent.com'  # Paste your Client ID
   GOOGLE_OAUTH_CLIENT_SECRET = 'GOCSPX-abc123xyz'  # Paste your Client Secret
   ```

4. **Save the file** (Ctrl + S)

5. **Restart your Django server:**
   - Stop the server (Ctrl + C in terminal)
   - Run again: `python manage.py runserver`

### 🎉 DONE! Test It:

1. Go to: **http://127.0.0.1:8000/users/**
2. Click **"Continue with Google"**
3. Select your Google account
4. ✅ You're logged in!

---

## 📸 Screenshot Guide

If you need visual help, here's what each screen looks like:

### Google Cloud Console - New Project:
```
┌─────────────────────────────────────┐
│ New Project                         │
├─────────────────────────────────────┤
│ Project name: FTC Marketplace       │
│ Location: No organization           │
│                                     │
│              [CREATE]               │
└─────────────────────────────────────┘
```

### OAuth Consent Screen:
```
┌─────────────────────────────────────┐
│ Edit app registration               │
├─────────────────────────────────────┤
│ App name: FTC - Farmer to Consumer  │
│ User support email: your@gmail.com  │
│ Developer email: your@gmail.com     │
│                                     │
│         [SAVE AND CONTINUE]         │
└─────────────────────────────────────┘
```

### Create OAuth Client ID:
```
┌─────────────────────────────────────┐
│ Create OAuth client ID              │
├─────────────────────────────────────┤
│ Application type:                   │
│ ○ Web application ✓                 │
│                                     │
│ Name: FTC Web Client                │
│                                     │
│ Authorized JavaScript origins:      │
│ http://localhost:8000               │
│ http://127.0.0.1:8000              │
│                                     │
│ Authorized redirect URIs:           │
│ http://localhost:8000/users/google/ │
│   callback/                         │
│ http://127.0.0.1:8000/users/google/ │
│   callback/                         │
│                                     │
│              [CREATE]               │
└─────────────────────────────────────┘
```

---

## ⚠️ Common Issues

**Issue**: "redirect_uri_mismatch" error
**Fix**: Make sure you added BOTH redirect URIs with the trailing slash:
- `http://localhost:8000/users/google/callback/`
- `http://127.0.0.1:8000/users/google/callback/`

**Issue**: Still shows "not configured" message
**Fix**: 
- Check you pasted credentials in `settings.py` correctly
- Restart Django server
- Clear browser cache (Ctrl + Shift + Del)

**Issue**: "invalid_client" error
**Fix**: Double-check Client ID and Client Secret are copied exactly (no extra spaces)

---

## 🎯 What Happens After Setup?

When users click "Continue with Google":
1. Redirects to Google sign-in page
2. User selects their Google account
3. Google sends user info back to FTC
4. If email exists: Logs them in
5. If new user: Creates account automatically
6. User is logged in! ✅

---

**Need help?** The detailed guide with screenshots is in `GOOGLE_OAUTH_SETUP.md`

Your page already looks perfect - just need these credentials to make the button work! 🚀

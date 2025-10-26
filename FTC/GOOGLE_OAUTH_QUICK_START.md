# Google OAuth Setup - Quick Start Guide

## ✅ What's Ready

Your FTC project now has **complete Google Sign-In functionality**:

✅ **Modern Login Page** - `/users/` with "Continue with Google" button
✅ **Modern Signup Page** - `/users/add` with "Sign up with Google" button  
✅ **Backend Code** - Complete OAuth handler in `users/google_auth.py`
✅ **URL Routes** - `/users/google-login/` and `/users/google/callback/`
✅ **Auto Account Creation** - Creates user accounts automatically from Google
✅ **Session Management** - Logs users in seamlessly

## 🚀 Quick Setup (5 Minutes)

### Step 1: Install Google Auth Library

```bash
pip install google-auth google-auth-oauthlib google-auth-httplib2 requests
```

### Step 2: Get Google OAuth Credentials

1. **Go to Google Cloud Console**: https://console.cloud.google.com/
2. **Create New Project**:
   - Click "Select a project" → "NEW PROJECT"
   - Name: `FTC Marketplace`
   - Click "CREATE"

3. **Configure OAuth Consent Screen**:
   - Go to "APIs & Services" → "OAuth consent screen"
   - User Type: **External**
   - App name: `FTC - Farmer to Consumer`
   - User support email: `charanneerukonda1@gmail.com`
   - Developer contact: `charanneerukonda1@gmail.com`
   - Click "SAVE AND CONTINUE" through all screens

4. **Create OAuth 2.0 Credentials**:
   - Go to "APIs & Services" → "Credentials"
   - Click "CREATE CREDENTIALS" → "OAuth client ID"
   - Application type: **Web application**
   - Name: `FTC Web Client`
   
   **Authorized JavaScript origins:**
   ```
   http://localhost:8000
   http://127.0.0.1:8000
   ```
   
   **Authorized redirect URIs:**
   ```
   http://localhost:8000/users/google/callback/
   http://127.0.0.1:8000/users/google/callback/
   ```
   
   - Click "CREATE"
   - **COPY** your Client ID and Client Secret

### Step 3: Update Django Settings

Open `FTC/settings.py` and add at the end:

```python
# Google OAuth Configuration
GOOGLE_OAUTH_CLIENT_ID = 'paste-your-client-id-here.apps.googleusercontent.com'
GOOGLE_OAUTH_CLIENT_SECRET = 'paste-your-client-secret-here'
GOOGLE_OAUTH_REDIRECT_URI = 'http://127.0.0.1:8000/users/google/callback/'
```

Replace the placeholders with your actual credentials from Step 2.

### Step 4: Restart Server & Test

```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000/users/

Click "Continue with Google" → Select your Google account → Done! ✅

## 🎨 How It Works

### For New Users:
1. Click "Sign up with Google" or "Continue with Google"
2. Select Google account
3. **Account automatically created** with:
   - Name from Google profile
   - Email from Google
   - Auto-generated username
   - Profile picture from Google
   - Role: Customer (user_level_id = 2)
4. Logged in immediately

### For Existing Users:
1. Click "Continue with Google"
2. Select Google account
3. System finds existing account by email
4. Logged in immediately

## 📁 Files Created/Modified

### New Files:
- ✅ `users/templates/signup.html` - Modern signup page
- ✅ `users/google_auth.py` - OAuth authentication handler
- ✅ `GOOGLE_OAUTH_QUICK_START.md` - This guide

### Modified Files:
- ✅ `users/templates/login.html` - Added Google Sign-In button
- ✅ `users/views.py` - Added `google_login()` and `google_callback()` views
- ✅ `users/urls.py` - Added OAuth routes
- ✅ `GOOGLE_OAUTH_SETUP.md` - Updated with complete instructions

## 🔒 Security Features

✅ **Email Verification** - Only Google-verified emails accepted
✅ **Secure Tokens** - Google ID tokens verified server-side
✅ **Random Passwords** - Auto-generated for Google users
✅ **No Password Storage** - Google users can't login with password

## 🧪 Testing Checklist

- [ ] Install `pip install google-auth google-auth-oauthlib google-auth-httplib2 requests`
- [ ] Create Google Cloud project
- [ ] Configure OAuth consent screen
- [ ] Create OAuth credentials
- [ ] Add credentials to `settings.py`
- [ ] Restart Django server
- [ ] Test login with Google on `/users/`
- [ ] Test signup with Google on `/users/add`
- [ ] Verify account created in database
- [ ] Check session variables set correctly

## 🐛 Troubleshooting

### "redirect_uri_mismatch" error:
- Ensure redirect URI in Google Console EXACTLY matches:
  `http://127.0.0.1:8000/users/google/callback/`
- Include the trailing slash!

### "Google Sign-In is not configured" message:
- Check `GOOGLE_OAUTH_CLIENT_ID` is in `settings.py`
- Restart Django server after adding settings

### User account not created:
- Check terminal/console for error messages
- Verify email is unique (not already in database)
- Check database connection

### Can't import google.oauth2:
- Run: `pip install google-auth google-auth-oauthlib`

## 📱 For Production

When deploying to live server:

1. Add your domain to Google Console:
   ```
   https://yourdomain.com
   https://yourdomain.com/users/google/callback/
   ```

2. Update `settings.py`:
   ```python
   GOOGLE_OAUTH_REDIRECT_URI = 'https://yourdomain.com/users/google/callback/'
   ```

3. **IMPORTANT**: Move credentials to environment variables:
   ```python
   import os
   GOOGLE_OAUTH_CLIENT_ID = os.environ.get('GOOGLE_CLIENT_ID')
   GOOGLE_OAUTH_CLIENT_SECRET = os.environ.get('GOOGLE_CLIENT_SECRET')
   ```

## 🎯 Summary

✅ **Login Page**: Modern design with Google Sign-In
✅ **Signup Page**: Modern design with Google Sign-Up
✅ **Backend**: Complete OAuth flow implemented
✅ **Auto Account**: Creates users from Google profiles
✅ **Secure**: Verifies tokens, validates emails
✅ **Ready to Use**: Just add credentials and go!

---

**Need Help?** Check the detailed guide in `GOOGLE_OAUTH_SETUP.md`

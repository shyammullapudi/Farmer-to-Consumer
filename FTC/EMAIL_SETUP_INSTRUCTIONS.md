# Email Notification Setup Instructions

## ✅ Email System is Already Configured!

Your FTC project already has email notifications set up. When a customer places an order:
- ✉️ **Admin** receives a notification email
- ✉️ **Customer** receives an order confirmation email

## 🔧 How to Enable Real Email Sending (Instead of Console)

Currently, emails are being printed to the console (terminal). To send **real emails**, follow these steps:

### Step 1: Generate Gmail App Password

1. Go to your Google Account: https://myaccount.google.com/
2. Click on **Security** (left sidebar)
3. Enable **2-Step Verification** (if not already enabled)
4. After enabling 2-Step Verification, scroll down and click on **App passwords**
5. Select **Mail** as the app and **Windows Computer** as the device
6. Click **Generate**
7. **Copy the 16-character password** (it looks like: `abcd efgh ijkl mnop`)

### Step 2: Update settings.py

1. Open: `FTC/settings.py`
2. Find the line:
   ```python
   EMAIL_HOST_PASSWORD = 'your-gmail-app-password'
   ```
3. Replace `'your-gmail-app-password'` with the 16-character password you copied:
   ```python
   EMAIL_HOST_PASSWORD = 'abcd efgh ijkl mnop'
   ```
4. Save the file

### Step 3: Verify Email Address

Make sure this line in `settings.py` has your correct email:
```python
EMAIL_HOST_USER = 'charanneerukonda1@gmail.com'
ADMIN_EMAIL = 'charanneerukonda1@gmail.com'
```

### Step 4: Test the System

1. Restart your Django server
2. Place a test order as a customer
3. Check your email inbox - you should receive:
   - **Admin email**: New order notification
   - **Customer email**: Order confirmation

## 📧 Email Features Currently Implemented

### When Customer Places Order:
✅ Admin receives notification with:
- Order ID
- Customer details (name, email, mobile)
- Order total
- Payment method
- Delivery address

✅ Customer receives confirmation with:
- Order ID and date
- Order total
- Payment method
- Delivery address
- Order status

## 🔄 Switching Between Console and Real Emails

### For Development (Print to Console):
In `settings.py`, use:
```python
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

### For Production (Send Real Emails):
In `settings.py`, use:
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'charanneerukonda1@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password-here'
```

## 📱 SMS Notifications (Future Feature)

SMS notifications are not yet implemented, but the structure is ready. To add SMS:

1. Sign up for an SMS service provider (e.g., Twilio, MSG91, Fast2SMS)
2. Get your API credentials
3. Add to `settings.py`:
```python
SMS_API_KEY = 'your-api-key'
SMS_SENDER_ID = 'FTCPLAT'
ADMIN_MOBILE = '+919XXXXXXXXX'
```
4. Update `email_utils.py` to include SMS sending functions

## 🐛 Troubleshooting

### Emails not sending?

1. **Check Gmail App Password**: Make sure you copied it correctly (16 characters, no spaces)
2. **Check 2-Step Verification**: It must be enabled on your Google account
3. **Check Server Console**: Look for error messages starting with ❌
4. **Check Spam Folder**: Sometimes emails go to spam initially
5. **Verify Email Address**: Make sure the email in settings.py is correct

### Still not working?

Check the server console for detailed error messages. The system prints:
- 🔄 When attempting to send emails
- ✅ When emails are sent successfully
- ❌ When there are errors (with error details)

## 📝 Files Modified for Email System

- `FTC/settings.py` - Email configuration
- `FTC/email_utils.py` - Email sending functions
- `products/views.py` - Calls email functions when order is placed

## 🎯 Current Status

✅ Email system code is complete and functional
✅ Admin notifications implemented
✅ Customer confirmation implemented
⏳ Just needs Gmail App Password to send real emails
❌ SMS not implemented yet

---
**Note**: Currently using console backend (emails print to terminal). Follow Step 1-3 above to enable real email sending!

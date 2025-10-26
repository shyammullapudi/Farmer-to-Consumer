# FTC Email Notification System - Setup Guide

## ✅ Features Implemented

### 1. **Order Placement Notifications**
When a customer places an order:
- ✉️ **Admin receives**: New order notification with all details
- ✉️ **Customer receives**: Order confirmation email

### 2. **Order Status Update Notifications**
When admin updates order status:
- ✉️ **Customer receives**: Status update email
- Supported statuses:
  - Confirmed
  - Packed
  - Dispatched
  - Delivered
  - Cancelled

## 📧 Email Configuration

### Current Setup (Development)
```python
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```
- Emails are printed to console/terminal
- No actual emails sent
- Perfect for testing

### Production Setup (Gmail Example)
To send real emails, update `FTC/settings.py`:

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'  # Use App Password, not regular password
DEFAULT_FROM_EMAIL = 'FTC Platform <your-email@gmail.com>'
ADMIN_EMAIL = 'admin@ftc.com'  # Admin email to receive notifications
```

### How to Get Gmail App Password:
1. Go to Google Account settings
2. Security → 2-Step Verification (enable it)
3. App Passwords → Generate new app password
4. Copy the 16-character password
5. Use it in EMAIL_HOST_PASSWORD

## 📨 Email Templates

### 1. New Order Notification (to Admin)
```
Subject: New Order Received - Order #123

Contains:
- Order ID
- Customer name, email, mobile
- Total amount
- Payment method
- Delivery address
- Order date
```

### 2. Order Confirmation (to Customer)
```
Subject: Order Confirmed - Order #123

Contains:
- Order summary
- Total amount
- Payment method
- Delivery address
- Tracking instructions
```

### 3. Order Status Update (to Customer)
```
Subject: Order Status Update - Order #123

Contains:
- New status
- Status-specific message
- Order details
- Tracking link
```

## 🔔 Notification Flow

### Customer Places Order:
1. Customer fills cart
2. Proceeds to payment
3. Selects payment method (Card/COD)
4. Clicks "Place Order"
5. **→ Admin gets email notification**
6. **→ Customer gets confirmation email**
7. Success message displayed

### Admin Updates Order Status:
1. Admin logs in
2. Goes to Order Report
3. Clicks edit on an order
4. Changes status dropdown
5. Saves
6. **→ Customer gets status update email**
7. Success message displayed

## 📱 Console Output (Development Mode)

When emails are sent, you'll see in terminal:
```
✅ Admin notification sent for Order #123
✅ Customer confirmation sent to customer@email.com
✅ Status update sent to customer@email.com - Status: Confirmed
```

## 🚀 Testing the System

### Test Order Placement:
1. Register/login as customer
2. Shop products → Add to cart
3. Checkout → Select payment method
4. Place order
5. **Check terminal for email output**

### Test Status Update:
1. Login as admin
2. Go to Order Report
3. Edit an order
4. Change status to "Confirmed"
5. Save
6. **Check terminal for email output**

## 🎨 Email Content Customization

Edit `FTC/email_utils.py` to customize:
- Email subjects
- Email body text
- Status messages
- Email styling (HTML emails can be added)

## 📊 Email Functions

### Available Functions:
1. `send_order_notification_to_admin(order_details)`
2. `send_order_confirmation_to_customer(order_details)`
3. `send_order_status_update_to_customer(order_details, new_status)`
4. `send_admin_dashboard_notification(message_text)`

## 🔧 Troubleshooting

### Email not sending in production?
- Check Gmail App Password is correct
- Ensure 2-Step Verification is enabled
- Check firewall/antivirus isn't blocking port 587
- Verify EMAIL_HOST_USER and EMAIL_HOST_PASSWORD are correct

### Customer not receiving emails?
- Check customer's email is correctly saved in database
- Verify email isn't in spam folder
- Check console output for error messages

## 🌟 Future Enhancements

Can be added:
- ✅ SMS notifications
- ✅ WhatsApp notifications
- ✅ Push notifications
- ✅ HTML email templates with images
- ✅ Email tracking (read receipts)
- ✅ Farmer notifications for their products
- ✅ Low stock alerts

## 📝 Files Modified

1. **FTC/settings.py** - Email configuration
2. **FTC/email_utils.py** - Email sending functions (NEW)
3. **products/views.py** - Payment and order_edit functions updated

---
**FTC - Farmer to Consumer Platform**
Email Notification System v1.0

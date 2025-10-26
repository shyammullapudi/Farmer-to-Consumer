# 🚀 FTC Application - Deployment & Access Guide

## 📋 Table of Contents
1. [User Access Methods](#user-access-methods)
2. [For Development (Current Setup)](#for-development-current-setup)
3. [For Production Deployment](#for-production-deployment)
4. [User Roles & Permissions](#user-roles--permissions)
5. [How to Give Access](#how-to-give-access)

---

## 🔐 User Access Methods

### **Current Login Credentials:**

**Admin Account:**
- URL: http://127.0.0.1:8000/users/
- Username: `admin`
- Password: `admin123`
- Access Level: Full system control (All 11 dashboard features)

**Sample Customer Account:**
- URL: http://127.0.0.1:8000/users/
- Username: `1234`
- Password: (user-created during registration)
- Access Level: Customer features (Browse, Order, Cart)

---

## 💻 For Development (Current Setup)

### **Local Network Access:**

**Step 1: Find Your IP Address**
```powershell
ipconfig
# Look for "IPv4 Address" under your active network adapter
# Example: 192.168.1.100
```

**Step 2: Modify Django Settings**
Open `FTC/settings.py` and add your IP:
```python
ALLOWED_HOSTS = ['127.0.0.1', 'localhost', '192.168.1.100', '*']
```

**Step 3: Run Server on Network**
```powershell
python manage.py runserver 0.0.0.0:8000
```

**Step 4: Share Access**
- **On Same WiFi/Network:**
  - Customers access: `http://192.168.1.100:8000/`
  - Registration: `http://192.168.1.100:8000/users/add`
  - Login: `http://192.168.1.100:8000/users/`

---

## 🌐 For Production Deployment

### **Option A: Free Hosting (Recommended for Testing)**

#### **1. PythonAnywhere (Free Tier)**
- **Pros:** Easy Django setup, free MySQL, good for small projects
- **Cons:** Limited traffic on free tier
- **Steps:**
  1. Create account at www.pythonanywhere.com
  2. Upload project files
  3. Configure MySQL database
  4. Set up WSGI file
  5. Get URL: `yourusername.pythonanywhere.com`

#### **2. Railway.app (Free $5 Credit)**
- **Pros:** Easy deployment, automatic HTTPS
- **Cons:** Credit expires
- **Steps:**
  1. Connect GitHub repository
  2. Add MySQL service
  3. Set environment variables
  4. Deploy automatically

#### **3. Render.com (Free Tier)**
- **Pros:** Free PostgreSQL, auto-deploys from GitHub
- **Cons:** Slower cold starts
- **Steps:**
  1. Create web service from GitHub
  2. Add PostgreSQL database
  3. Configure build commands
  4. Deploy

### **Option B: Paid Hosting (For Production)**

#### **1. DigitalOcean ($5-10/month)**
- VPS with full control
- Install Python, MySQL, Nginx
- Configure domain name

#### **2. AWS/Google Cloud/Azure**
- Enterprise-grade hosting
- Scalable resources
- More complex setup

#### **3. Shared Hosting (HostGator, Bluehost)**
- $5-15/month
- cPanel with Python support
- Limited customization

---

## 👥 User Roles & Permissions

### **Admin (user_level_id = 1)**
✅ Product Management (Add/Edit/Delete/View)
✅ Farmer Management (Add/Edit/Delete/View)
✅ Product Type Management
✅ Customer Management (View/Edit)
✅ Order Management (View/Edit Status)
✅ Stock Management
✅ Reports (Products, Farmers, Customers, Orders)
✅ User Account Management

### **Customer (user_level_id = 2)**
✅ Browse Products
✅ Search & Filter Products
✅ Add to Cart
✅ Place Orders
✅ View Order History
✅ Update Profile
✅ Change Password

### **Farmer/Vendor (Listed in Company Table)**
📝 Currently stored as company records
📝 Can be linked to user accounts for login (requires custom implementation)

---

## 🎯 How to Give Access

### **Method 1: Self-Registration (Customers)**

**For Customers to Register:**
1. Visit homepage: `http://yourserver:8000/`
2. Click **"Register"** link in navigation menu
3. Fill registration form:
   - Name, Username, Email, Password
   - Mobile, Gender, Date of Birth
   - Address details (Country, State, City)
   - Upload photo (optional)
4. Click "Submit"
5. Redirected to login page
6. Login with credentials
7. Access customer dashboard

**Registration URL:** `http://yourserver:8000/users/add`

### **Method 2: Admin Creates Account (Controlled Access)**

**For Admin to Create Customer/Farmer Accounts:**
1. Login as admin
2. Go to dashboard
3. Click **"Add User"** button
4. Fill user details
5. Select user level (1=Admin, 2=Customer)
6. Submit
7. Share credentials with user

**Add User URL:** `http://yourserver:8000/users/add`

### **Method 3: Bulk User Import (Advanced)**

**For importing multiple users:**
```powershell
# Create CSV file with user data
mysql -u root ftc -e "
INSERT INTO users_user (user_name, user_username, user_password, user_email, 
user_mobile, user_level_id, user_gender, user_country, user_state, user_city) 
VALUES 
('John Farmer', 'john123', 'password123', 'john@farm.com', '9876543210', 2, 'Male', 1, 1, 1),
('Jane Doe', 'jane456', 'password456', 'jane@email.com', '9876543211', 2, 'Female', 1, 1, 2);
"
```

---

## 📊 Database Backup & Restore

### **Backup Database:**
```powershell
mysqldump -u root ftc > FTC_backup_$(Get-Date -Format "yyyyMMdd").sql
```

### **Restore Database:**
```powershell
mysql -u root ftc < FTC_backup_20251009.sql
```

---

## 🔒 Security Best Practices

### **Before Going Live:**

1. **Change Admin Password:**
```sql
mysql -u root ftc -e "
UPDATE users_user 
SET user_password = 'NewSecurePassword123!' 
WHERE user_username = 'admin';
"
```

2. **Update Django Settings:**
```python
# FTC/settings.py
DEBUG = False  # Disable debug mode
SECRET_KEY = 'generate-new-secret-key-here'
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
```

3. **Enable HTTPS:**
- Get SSL certificate (Let's Encrypt is free)
- Configure Nginx/Apache with SSL

4. **Set Strong Database Password:**
```sql
ALTER USER 'root'@'localhost' IDENTIFIED BY 'strong_password_here';
```

5. **Update Database Settings:**
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'ftc',
        'USER': 'root',
        'PASSWORD': 'strong_password_here',  # Add password
        'HOST': 'localhost',
        'PORT': '3306'
    }
}
```

---

## 📧 Email Configuration (Optional)

**For sending order confirmations, password resets:**

Add to `FTC/settings.py`:
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
DEFAULT_FROM_EMAIL = 'FTC Farm Trading <noreply@ftc.com>'
```

---

## 📱 Mobile Access

**For customers to access from mobile devices:**
1. Ensure server is accessible on network
2. Share URL: `http://your-ip:8000/`
3. Responsive design already implemented
4. Works on Android, iOS, tablets

---

## 🎓 Training Users

### **Customer Training:**
1. How to register
2. How to browse products
3. How to add items to cart
4. How to place orders
5. How to track orders

### **Admin Training:**
1. How to add products
2. How to manage inventory
3. How to update order status
4. How to view reports
5. How to manage customers

---

## 📞 Support & Troubleshooting

### **Common Issues:**

**Issue:** "Can't access from another device"
- Solution: Check firewall, use `0.0.0.0:8000`, verify IP address

**Issue:** "Registration not working"
- Solution: Check database connection, verify all form fields

**Issue:** "Orders not showing"
- Solution: Verify order tables exist, check user_id matching

**Issue:** "Images not loading"
- Solution: Check MEDIA_URL and MEDIA_ROOT settings

---

## 📈 Next Steps

1. ✅ Test all features locally
2. ✅ Create test customer accounts
3. ✅ Place sample orders
4. ✅ Verify reports
5. 📋 Choose hosting provider
6. 📋 Set up domain name (optional)
7. 📋 Deploy to production
8. 📋 Train users
9. 📋 Go live!

---

## 📞 Quick Reference

| Feature | URL | Who Can Access |
|---------|-----|----------------|
| Homepage | http://127.0.0.1:8000/ | Everyone |
| Login | http://127.0.0.1:8000/users/ | Everyone |
| Register | http://127.0.0.1:8000/users/add | Everyone |
| Admin Dashboard | http://127.0.0.1:8000/users/dashboard | Admin only |
| Customer Dashboard | http://127.0.0.1:8000/users/dashboard | Customers |
| Products | http://127.0.0.1:8000/products/ | Everyone |
| Add Product | http://127.0.0.1:8000/products/add/ | Admin only |
| View Cart | http://127.0.0.1:8000/products/cart_listing | Logged in users |

---

## 🎉 Current System Status

- ✅ 16 Products loaded
- ✅ 4 Farmers/Companies
- ✅ 4 Product categories
- ✅ 2 User accounts (1 admin, 1 customer)
- ✅ Complete location data (India: 36 states, 115+ cities)
- ✅ Order system functional
- ✅ All admin features working
- ✅ Customer registration enabled
- ✅ Server running successfully

**System Ready for Use!** 🚀

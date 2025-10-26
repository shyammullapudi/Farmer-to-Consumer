# 🔑 FTC Application - Quick Access Guide

## 🌐 Application URLs

### **Local Development (Current)**
- **Homepage:** http://127.0.0.1:8000/
- **Login Page:** http://127.0.0.1:8000/users/
- **Customer Registration:** http://127.0.0.1:8000/users/add
- **Products:** http://127.0.0.1:8000/products/

### **Network Access (Same WiFi)**
First find your IP address:
```powershell
ipconfig
# Look for IPv4 Address, e.g., 192.168.1.100
```

Then share this URL with customers:
- **Access URL:** http://192.168.1.100:8000/

---

## 👤 Login Credentials

### **ADMIN ACCESS**
```
URL: http://127.0.0.1:8000/users/
Username: admin
Password: admin123
Access: Full system control
```

**Admin Can:**
- ✅ View all products, farmers, customers, orders
- ✅ Add/Edit/Delete products
- ✅ Add/Edit/Delete farmers
- ✅ Add/Edit/Delete product types
- ✅ Manage customer accounts
- ✅ Update order status
- ✅ View all reports

### **SAMPLE CUSTOMER ACCESS**
```
URL: http://127.0.0.1:8000/users/
Username: 1234
Password: (user-created password)
Access: Customer features only
```

**Customer Can:**
- ✅ Browse products
- ✅ Add items to cart
- ✅ Place orders
- ✅ View order history
- ✅ Update profile
- ✅ Change password

---

## 📝 How Customers Register

### **Step-by-Step Registration:**

1. **Visit Homepage**
   - Go to: http://127.0.0.1:8000/

2. **Click "Register" Link**
   - Located in top navigation menu
   - OR directly visit: http://127.0.0.1:8000/users/add

3. **Fill Registration Form:**
   - **Personal Info:**
     - Full Name
     - Username (for login)
     - Email
     - Password
     - Mobile Number
     - Gender (Male/Female)
     - Date of Birth
   
   - **Address Info:**
     - Address Line 1
     - Country (Select from dropdown)
     - State (Select from dropdown - 36 Indian states available)
     - City (Select from dropdown - 115+ cities available)
   
   - **Optional:**
     - Upload Profile Photo

4. **Submit**
   - Click submit button
   - Account created automatically as Customer (user_level = 2)

5. **Login**
   - Redirected to login page
   - Enter username and password
   - Access customer dashboard

---

## 🏢 How Farmers Get Access

### **Option 1: Admin Creates Farmer Company**

**Admin Steps:**
1. Login as admin
2. Go to Dashboard
3. Click "Add Farmer" button
4. Fill farmer/company details:
   - Company Name
   - Contact Person
   - Email
   - Phone
   - Address
   - Type of Products
5. Submit

**URL:** http://127.0.0.1:8000/company/add

### **Option 2: Create Farmer User Account**

**Admin can create login accounts for farmers:**
1. Login as admin
2. Click "Add User" button
3. Fill details:
   - Name: Farmer's name
   - Username: For farmer login
   - Password: Temporary password
   - Email, Mobile, etc.
   - User Level: 2 (Customer) - *or create new level for farmers*
4. Share credentials with farmer

**URL:** http://127.0.0.1:8000/users/add

### **Option 3: Farmer Self-Registration**

Farmers can also register as customers and contact admin to upgrade their account.

---

## 🚀 Quick Start for Network Access

### **1. Start Django Server on Network**
```powershell
# Navigate to project folder
cd C:\Users\HP\OneDrive\Desktop\FTC\FTC

# Run server accessible from network
python manage.py runserver 0.0.0.0:8000
```

### **2. Share Access with Customers/Farmers**

**Find Your IP:**
```powershell
ipconfig
# Example output: IPv4 Address: 192.168.1.100
```

**Share URLs:**
- Homepage: `http://192.168.1.100:8000/`
- Register: `http://192.168.1.100:8000/users/add`
- Login: `http://192.168.1.100:8000/users/`

### **3. Update Settings (Important!)**

Edit `FTC/settings.py`:
```python
ALLOWED_HOSTS = ['127.0.0.1', 'localhost', '192.168.1.100', '*']
```

Replace `192.168.1.100` with your actual IP address.

---

## 📱 Access from Mobile Devices

**Customers can access from phones/tablets:**

1. **Ensure device on same WiFi network**
2. **Open browser on mobile**
3. **Type URL:** http://192.168.1.100:8000/
4. **Register or Login**
5. **Browse products, place orders**

✅ **Responsive design already implemented!**

---

## 🔐 Security Reminders

### **Before Sharing Access:**

1. **Change Admin Password:**
   ```sql
   mysql -u root ftc -e "
   UPDATE users_user 
   SET user_password = 'YourNewStrongPassword123!' 
   WHERE user_username = 'admin';
   "
   ```

2. **Check Firewall:**
   - Allow port 8000 in Windows Firewall
   - Or temporarily disable for testing

3. **Verify Database:**
   ```powershell
   mysql -u root -e "USE ftc; SELECT COUNT(*) FROM products_product;"
   ```

---

## 📊 Current System Data

| Item | Count | Status |
|------|-------|--------|
| Products | 16 | ✅ Loaded |
| Companies/Farmers | 4 | ✅ Loaded |
| Product Types | 4 | ✅ Loaded |
| Countries | 7 | ✅ Loaded |
| States (India) | 36 | ✅ Loaded |
| Cities | 115+ | ✅ Loaded |
| Users | 2 | ✅ Active |
| Orders | 2 | ✅ Sample |

---

## 📞 Common Customer Questions

**Q: How do I create an account?**
A: Click "Register" on homepage, fill the form, submit. Then login with your username/password.

**Q: I forgot my password?**
A: Contact admin to reset your password.

**Q: How do I place an order?**
A: Login → Browse Products → Add to Cart → Checkout

**Q: How do I track my order?**
A: Login → Dashboard → Click "My Orders"

**Q: Can I update my profile?**
A: Yes! Login → Dashboard → Click "My Account"

---

## 🎯 Admin Quick Actions

| Action | URL | Description |
|--------|-----|-------------|
| View All Products | /products/product-listing | Product inventory |
| Add Product | /products/add/ | New product form |
| View Farmers | /company/ | All farmers/vendors |
| Add Farmer | /company/add | New farmer form |
| View Customers | /users/report/2/ | Customer list |
| Add User | /users/add | Create account |
| View Orders | /products/order-listing | All orders |
| Product Types | /type/ | Category management |

---

## 📋 Distribution Checklist

### **Before Sharing Access:**
- [ ] Change admin password
- [ ] Test customer registration
- [ ] Test customer login
- [ ] Test product browsing
- [ ] Test order placement
- [ ] Verify all images loading
- [ ] Check database connection
- [ ] Start server on 0.0.0.0:8000
- [ ] Find your IP address
- [ ] Test access from another device
- [ ] Prepare user guide for customers

### **When Sharing:**
- [ ] Share homepage URL
- [ ] Share registration instructions
- [ ] Provide support contact
- [ ] Explain how to browse products
- [ ] Explain how to place orders

---

## 🆘 Troubleshooting

**Problem:** Can't access from another device
- Check if server running on `0.0.0.0:8000`
- Verify firewall settings
- Confirm both devices on same WiFi
- Try IP address instead of localhost

**Problem:** Registration page not working
- Check database connection
- Verify XAMPP MySQL is running
- Check server logs for errors

**Problem:** Products not showing
- Verify products in database
- Check image file paths
- Ensure MEDIA_URL configured

---

## 🎉 System Ready!

Your FTC application is ready for customers and farmers!

**Next Steps:**
1. Test registration process
2. Share URL with first customers
3. Monitor for any issues
4. Gather feedback
5. Make improvements

**Need Help?** Check the full `DEPLOYMENT_GUIDE.md` for detailed instructions.

---

**Last Updated:** October 9, 2025  
**System Status:** ✅ Operational  
**Server:** Running on port 8000  
**Database:** MySQL (ftc)

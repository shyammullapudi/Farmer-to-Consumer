# 🐟 Add Aquaculture & Meat Products to FTC

## Quick Setup Guide

### ✅ Step 1: Open phpMyAdmin

1. Make sure **XAMPP** is running (Apache + MySQL)
2. Open browser and go to: **http://localhost/phpmyadmin**
3. Select database: **`ftc`** (from left sidebar)

---

### ✅ Step 2: Add New Categories

Click on **SQL** tab at the top, then paste this query and click **Go**:

```sql
-- Add Aquaculture Products
INSERT INTO `type` (`type_name`, `type_description`) VALUES
('Aquaculture', 'Fresh aquaculture products - Fish, Prawns, Crabs from local fish farms');

-- Add Meat & Poultry Products
INSERT INTO `type` (`type_name`, `type_description`) VALUES
('Meat & Poultry', 'Fresh meat and poultry products - Chicken, Mutton, Eggs from local farms');
```

Click **Go** button to execute.

---

### ✅ Step 3: Verify Categories Added

Run this query to see all categories:

```sql
SELECT * FROM `type` ORDER BY `type_id`;
```

You should now see:
- Flower Seeds
- Vegetable Seeds
- Grain Seeds
- Organic Seeds
- **Aquaculture** ← NEW!
- **Meat & Poultry** ← NEW!

---

### ✅ Step 4: Add Products (Using Admin Panel - Easier!)

1. Log in to FTC as **Admin**
2. Go to **Administration** → **Add New Product**
3. Add products for each category:

#### **Aquaculture Products:**

**Fish:**
- Fresh Rohu Fish (1kg) - ₹200
- Fresh Catla Fish (1kg) - ₹220
- Fresh Tilapia Fish (1kg) - ₹180
- Fresh Pomfret Fish (500g) - ₹250

**Prawns:**
- Fresh Tiger Prawns (500g) - ₹350
- Fresh White Prawns (500g) - ₹300
- Medium Prawns (1kg) - ₹550

**Crabs:**
- Fresh Mud Crabs (500g) - ₹400
- Fresh Blue Crabs (500g) - ₹380

#### **Meat & Poultry Products:**

**Chicken:**
- Fresh Whole Chicken (1kg) - ₹180
- Chicken Breast (500g) - ₹140
- Chicken Legs (1kg) - ₹160
- Chicken Wings (500g) - ₹100

**Mutton:**
- Fresh Mutton (1kg) - ₹600
- Mutton Chops (500g) - ₹320
- Mutton Keema (500g) - ₹280
- Goat Meat (1kg) - ₹650

**Eggs:**
- Farm Fresh Eggs (12 pcs) - ₹60
- Organic Eggs (6 pcs) - ₹45
- Brown Eggs (12 pcs) - ₹70
- Country Eggs (10 pcs) - ₹80

---

### ✅ Step 5: Test on Website

1. Go to your FTC website: **http://127.0.0.1:8000/**
2. Log in as **Customer**
3. Click **Products** dropdown in navigation
4. You should see:
   - All Products
   - Flower Seeds
   - Vegetable Seeds
   - Grain Seeds
   - Organic Seeds
   - **Aquaculture** ← NEW!
   - **Meat & Poultry** ← NEW!

---

## 🖼️ Product Images

For product images, you can:

1. **Use uploaded images** in the `media` folder
2. **Add new images**: Upload via admin panel when adding products
3. **Sample images** already in media folder:
   - `fish-farming.jpg`
   - `crabs 2.jpg`
   - `prawns 2.jpeg`

---

## 📊 Quick SQL Reference

### Check all categories:
```sql
SELECT * FROM `type`;
```

### Check products by category:
```sql
SELECT p.product_name, t.type_name, p.product_price
FROM products_product p
JOIN type t ON p.product_type_id = t.type_id
WHERE t.type_name IN ('Aquaculture', 'Meat & Poultry')
ORDER BY t.type_name, p.product_name;
```

### Count products per category:
```sql
SELECT t.type_name, COUNT(p.product_id) as total_products
FROM type t
LEFT JOIN products_product p ON t.type_id = p.product_type_id
GROUP BY t.type_id
ORDER BY t.type_id;
```

---

## ✅ Done!

Your FTC marketplace now supports:
- 🌾 Agricultural Seeds (Flower, Vegetable, Grain, Organic)
- 🐟 **Aquaculture** (Fish, Prawns, Crabs)
- 🍗 **Meat & Poultry** (Chicken, Mutton, Eggs)

Customers can browse and order all these products! 🎉

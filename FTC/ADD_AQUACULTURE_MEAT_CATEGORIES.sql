-- Comprehensive Product Categories and Sample Products for FTC
-- Run this SQL in phpMyAdmin (http://localhost/phpmyadmin)
-- Database: ftc

-- ================================================
-- STEP 1: Add New Product Categories
-- ================================================

-- Add Aquaculture Products Category
INSERT INTO `type` (`type_name`, `type_description`) VALUES
('Aquaculture', 'Fresh aquaculture products - Fish, Prawns, Crabs from local fish farms');

-- Add Meat Products Category
INSERT INTO `type` (`type_name`, `type_description`) VALUES
('Meat & Poultry', 'Fresh meat and poultry products - Chicken, Mutton, Eggs from local farms');

-- ================================================
-- STEP 2: Sample Products (Optional - for testing)
-- ================================================

-- Note: Replace company_id with actual farmer IDs from your database
-- You can add these products through the admin panel instead

-- Aquaculture Products Examples:
/*
Fish:
- Fresh Rohu Fish (1kg)
- Fresh Catla Fish (1kg)
- Fresh Tilapia Fish (1kg)
- Fresh Pomfret Fish (500g)

Prawns:
- Fresh Tiger Prawns (500g)
- Fresh White Prawns (500g)
- Medium Prawns (1kg)

Crabs:
- Fresh Mud Crabs (500g)
- Fresh Blue Crabs (500g)
*/

-- Meat & Poultry Products Examples:
/*
Chicken:
- Fresh Whole Chicken (1kg)
- Chicken Breast (500g)
- Chicken Legs (1kg)
- Chicken Wings (500g)

Mutton:
- Fresh Mutton (1kg)
- Mutton Chops (500g)
- Mutton Keema (500g)
- Goat Meat (1kg)

Eggs:
- Farm Fresh Eggs (12 pcs)
- Organic Eggs (6 pcs)
- Brown Eggs (12 pcs)
- Country Eggs (10 pcs)
*/

-- ================================================
-- VERIFICATION QUERIES
-- ================================================

-- Check all product types
SELECT * FROM `type` ORDER BY `type_id`;

-- Count products by type
SELECT t.type_name, COUNT(p.product_id) as product_count
FROM `type` t
LEFT JOIN `products_product` p ON t.type_id = p.product_type_id
GROUP BY t.type_id, t.type_name
ORDER BY t.type_id;

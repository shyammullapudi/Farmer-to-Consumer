-- ========================================
-- RUN THIS IN PHPMYADMIN - DATABASE: ftc
-- ========================================

-- Add Aquaculture Category
INSERT INTO `type` (`type_name`, `type_description`) VALUES
('Aquaculture', 'Fresh Fish, Prawns & Crabs from local fish farms');

-- Add Meat & Poultry Category
INSERT INTO `type` (`type_name`, `type_description`) VALUES
('Meat & Poultry', 'Fresh Chicken, Mutton & Eggs from local farms');

-- Verify - Run this to check:
SELECT * FROM `type` ORDER BY `type_id`;

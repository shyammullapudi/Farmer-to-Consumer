-- Add New Product Categories to FTC
-- Run this SQL in phpMyAdmin or MySQL

-- Insert Aquaculture Products Category
INSERT INTO `type` (`type_name`, `type_description`) VALUES
('Aquaculture Products', 'Fresh aquaculture products including fish, prawns, and crabs');

-- Insert Meat Products Category
INSERT INTO `type` (`type_name`, `type_description`) VALUES
('Meat Products', 'Fresh meat products including chicken, mutton, and eggs');

-- Verify the new categories
SELECT * FROM `type`;

"""
Add sample Aquaculture and Meat & Poultry products to FTC
Uses existing images from media folder
"""

import mysql.connector

try:
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='ftc'
    )
    
    cursor = connection.cursor()
    
    # Get the category IDs
    cursor.execute("SELECT type_id, type_name FROM type WHERE type_name IN ('Aquaculture', 'Meat & Poultry')")
    categories = {row[1]: row[0] for row in cursor.fetchall()}
    
    # Get a sample farmer/company ID
    cursor.execute("SELECT company_id FROM company LIMIT 1")
    company_id = cursor.fetchone()[0]
    
    print("📦 Adding Sample Products...")
    print(f"   Using Company ID: {company_id}")
    print(f"   Aquaculture Category ID: {categories.get('Aquaculture', 'N/A')}")
    print(f"   Meat & Poultry Category ID: {categories.get('Meat & Poultry', 'N/A')}")
    print()
    
    # Get max product ID
    cursor.execute("SELECT MAX(product_id) FROM products_product")
    max_id = cursor.fetchone()[0] or 0
    product_id = max_id + 1
    
    # Sample Aquaculture Products (using existing images)
    aquaculture_products = [
        (product_id, '1', 'Fresh Rohu Fish (1kg)', str(categories['Aquaculture']), str(company_id), '200', '/media/fish-farming.jpg', 'Fresh Rohu fish caught daily from local fish farms. Rich in Omega-3 and protein.', '50'),
        (product_id+1, '1', 'Fresh Tiger Prawns (500g)', str(categories['Aquaculture']), str(company_id), '350', '/media/prawns 2.jpeg', 'Premium Tiger Prawns, fresh and cleaned. Perfect for grilling or curry.', '30'),
        (product_id+2, '1', 'Fresh Mud Crabs (500g)', str(categories['Aquaculture']), str(company_id), '400', '/media/crabs 2.jpg', 'Live Mud Crabs from coastal farms. Excellent source of protein and minerals.', '20'),
        (product_id+3, '1', 'Fresh Catla Fish (1kg)', str(categories['Aquaculture']), str(company_id), '220', '/media/fish-farming.jpg', 'Fresh Catla fish, locally sourced. Great for curries and frying.', '40'),
    ]
    
    product_id += 4
    
    # Sample Meat & Poultry Products (will use placeholder images for now)
    meat_products = [
        (product_id, '1', 'Fresh Whole Chicken (1kg)', str(categories['Meat & Poultry']), str(company_id), '180', '/media/home1.jpg', 'Farm-fresh whole chicken. Free-range and chemical-free.', '60'),
        (product_id+1, '1', 'Fresh Mutton (1kg)', str(categories['Meat & Poultry']), str(company_id), '600', '/media/home2.jpeg', 'Premium quality fresh mutton from local farms. Tender and lean.', '25'),
        (product_id+2, '1', 'Farm Fresh Eggs (12 pcs)', str(categories['Meat & Poultry']), str(company_id), '60', '/media/home3.jpg', 'Organic farm fresh eggs. Rich in protein and vitamins.', '100'),
        (product_id+3, '1', 'Chicken Breast (500g)', str(categories['Meat & Poultry']), str(company_id), '140', '/media/home1.jpg', 'Boneless chicken breast. High protein, low fat.', '45'),
    ]
    
    # Insert Aquaculture products
    print("🐟 Adding Aquaculture Products:")
    for product in aquaculture_products:
        cursor.execute("""
            INSERT INTO products_product 
            (product_id, product_vendor_id, product_name, product_type_id, product_company_id, 
             product_price, product_image, product_description, product_stock)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, product)
        print(f"   ✅ {product[2]} - ₹{product[5]}")
    
    # Insert Meat & Poultry products
    print("\n🍗 Adding Meat & Poultry Products:")
    for product in meat_products:
        cursor.execute("""
            INSERT INTO products_product 
            (product_id, product_vendor_id, product_name, product_type_id, product_company_id, 
             product_price, product_image, product_description, product_stock)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, product)
        print(f"   ✅ {product[2]} - ₹{product[5]}")
    
    connection.commit()
    
    print("\n🎉 SUCCESS! 8 Sample Products Added!")
    print("\n📋 Summary:")
    cursor.execute(f"SELECT COUNT(*) FROM products_product WHERE product_type_id = {categories['Aquaculture']}")
    print(f"   Aquaculture: {cursor.fetchone()[0]} products")
    cursor.execute(f"SELECT COUNT(*) FROM products_product WHERE product_type_id = {categories['Meat & Poultry']}")
    print(f"   Meat & Poultry: {cursor.fetchone()[0]} products")
    
    print("\n👉 Next Steps:")
    print("   1. Refresh your browser (Ctrl + F5)")
    print("   2. Click Products → Aquaculture to see fish products")
    print("   3. Click Products → Meat & Poultry to see meat products")
    print("   4. Upload better images via Admin panel if needed")
    
except mysql.connector.Error as error:
    print(f"❌ Database Error: {error}")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
    
finally:
    if connection.is_connected():
        cursor.close()
        connection.close()
        print("\n✅ Database connection closed.")

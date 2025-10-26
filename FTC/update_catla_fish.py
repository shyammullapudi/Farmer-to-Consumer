import requests

# Direct image URL for Catla fish
catla_url = "https://gumlet.assettype.com/downtoearth/2024-06/ba95a11d-ca63-4cbc-8c3a-333e95a709bf/0_08908900_1717856530_istock_1342231329.jpg?w=480&auto=format,compress&fit=max"
catla_path = r"C:\Users\HP\OneDrive\Desktop\FTC\FTC\media\catla-fish.jpg"

print("Downloading Fresh Catla fish image...")
try:
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    response = requests.get(catla_url, headers=headers, timeout=10)
    
    if response.status_code == 200:
        with open(catla_path, 'wb') as f:
            f.write(response.content)
        print(f"✓ Catla fish image saved: {catla_path}")
        print(f"  Image size: {len(response.content)} bytes")
        
        # Update database
        import mysql.connector
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='ftc'
        )
        cursor = conn.cursor()
        
        # Update Fresh Catla Fish product
        cursor.execute("""
            UPDATE products_product 
            SET product_image = '/uploads/catla-fish.jpg' 
            WHERE product_name LIKE '%Catla%'
        """)
        print(f"✓ Updated Fresh Catla Fish in database: {cursor.rowcount} product(s)")
        
        # Show current Aquaculture product images
        print("\n📋 Current Aquaculture product images:")
        cursor.execute("""
            SELECT product_id, product_name, product_image 
            FROM products_product 
            WHERE product_type_id = 5
            ORDER BY product_name
        """)
        results = cursor.fetchall()
        for row in results:
            print(f"  {row[1]:<35} {row[2]}")
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print("\n✅ Fresh Catla Fish image updated successfully!")
    else:
        print(f"✗ Failed: Status code {response.status_code}")
except Exception as e:
    print(f"✗ Error: {e}")

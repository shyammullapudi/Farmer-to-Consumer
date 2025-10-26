import requests

# Direct image URL for Rohu fish
rohu_url = "https://cdn.tasteatlas.com/images/ingredients/1a44ebeb67694b548ad22d115c69782b.jpg?w=600"
rohu_path = r"C:\Users\HP\OneDrive\Desktop\FTC\FTC\media\rohu-fish.jpg"

print("Downloading Fresh Rohu fish image...")
try:
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    response = requests.get(rohu_url, headers=headers, timeout=10)
    
    if response.status_code == 200:
        with open(rohu_path, 'wb') as f:
            f.write(response.content)
        print(f"✓ Rohu fish image saved: {rohu_path}")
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
        
        # Update Fresh Rohu Fish product
        cursor.execute("""
            UPDATE products_product 
            SET product_image = '/uploads/rohu-fish.jpg' 
            WHERE product_name LIKE '%Rohu%'
        """)
        print(f"✓ Updated Fresh Rohu Fish in database: {cursor.rowcount} product(s)")
        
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
        
        print("\n✅ Fresh Rohu Fish image updated successfully!")
    else:
        print(f"✗ Failed: Status code {response.status_code}")
except Exception as e:
    print(f"✗ Error: {e}")

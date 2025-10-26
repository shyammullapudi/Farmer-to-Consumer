import requests

# Direct image URL from iStock
chicken_breast_url = "https://media.istockphoto.com/id/1400102034/photo/chicken-breast-isolated-raw-chicken-fillet-on-white-background-poultry-raw-chicken-meat-with.jpg?s=612x612&w=0&k=20&c=xcNODBIArV_LvkpZ847Lqc4rQtNjeloeACpn-7nTaFg="
chicken_breast_path = r"C:\Users\HP\OneDrive\Desktop\FTC\FTC\media\chicken-breast.jpg"

print("Downloading chicken breast image...")
try:
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    response = requests.get(chicken_breast_url, headers=headers, timeout=10)
    
    if response.status_code == 200:
        with open(chicken_breast_path, 'wb') as f:
            f.write(response.content)
        print(f"✓ Chicken breast image saved: {chicken_breast_path}")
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
        
        # Update only Chicken Breast product
        cursor.execute("""
            UPDATE products_product 
            SET product_image = '/uploads/chicken-breast.jpg' 
            WHERE product_name LIKE '%Chicken Breast%'
        """)
        print(f"✓ Updated Chicken Breast products in database: {cursor.rowcount}")
        
        # Show current product images
        print("\n📋 Current Meat & Poultry product images:")
        cursor.execute("""
            SELECT product_id, product_name, product_image 
            FROM products_product 
            WHERE product_type_id = 6
            ORDER BY product_name
        """)
        results = cursor.fetchall()
        for row in results:
            print(f"  {row[1]:<35} {row[2]}")
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print("\n✅ Chicken Breast image updated successfully!")
    else:
        print(f"✗ Failed: Status code {response.status_code}")
except Exception as e:
    print(f"✗ Error: {e}")

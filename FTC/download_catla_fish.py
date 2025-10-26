import requests

# Try alternative Catla fish image
catla_url = "https://images.pexels.com/photos/4666751/pexels-photo-4666751.jpeg?auto=compress&cs=tinysrgb&w=800"
catla_path = r"C:\Users\HP\OneDrive\Desktop\FTC\FTC\media\catla-fish.jpg"

print("Downloading Catla fish image (alternative source)...")
try:
    response = requests.get(catla_url, timeout=10)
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
        cursor.execute("UPDATE products_product SET product_image = '/uploads/catla-fish.jpg' WHERE product_name LIKE '%Catla%'")
        print(f"✓ Updated Catla fish products in database: {cursor.rowcount}")
        conn.commit()
        cursor.close()
        conn.close()
    else:
        print(f"✗ Failed: Status code {response.status_code}")
except Exception as e:
    print(f"✗ Error: {e}")

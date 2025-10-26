"""
Download chicken image and update products
"""

import requests
import mysql.connector
from pathlib import Path

# Direct image URL from Pexels
image_url = "https://images.pexels.com/photos/2255459/pexels-photo-2255459.jpeg?cs=srgb&dl=pexels-alexasfotos-2255459.jpg&fm=jpg"
image_filename = "chicken.jpg"
media_path = r"C:\Users\HP\OneDrive\Desktop\FTC\FTC\media"
image_save_path = Path(media_path) / image_filename

try:
    # Download the image
    print(f"📥 Downloading chicken image from Pexels...")
    response = requests.get(image_url, stream=True)
    response.raise_for_status()
    
    # Save the image
    with open(image_save_path, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)
    
    print(f"✅ Image saved to: {image_save_path}")
    
    # Update database
    print("\n🔄 Updating chicken products in database...")
    
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='ftc'
    )
    
    cursor = connection.cursor()
    
    # Update all chicken products to use the new image
    cursor.execute("""
        UPDATE products_product 
        SET product_image = '/media/chicken.jpg'
        WHERE product_name LIKE '%Chicken%'
    """)
    
    affected_rows = cursor.rowcount
    connection.commit()
    
    print(f"✅ Updated {affected_rows} chicken products")
    
    # Show updated products
    cursor.execute("""
        SELECT product_id, product_name, product_price, product_image 
        FROM products_product 
        WHERE product_name LIKE '%Chicken%'
    """)
    
    print("\n📦 Updated Chicken Products:")
    for row in cursor.fetchall():
        print(f"   {row[0]}. {row[1]} - ₹{row[2]}")
        print(f"      Image: {row[3]}")
    
    print("\n🎉 SUCCESS! Chicken image downloaded and products updated!")
    print("\n👉 Next Steps:")
    print("   1. Refresh your browser (Ctrl + F5)")
    print("   2. Go to Products → Meat & Poultry")
    print("   3. You'll see chicken products with the new image!")
    
    cursor.close()
    connection.close()
    
except requests.exceptions.RequestException as e:
    print(f"❌ Error downloading image: {e}")
except mysql.connector.Error as e:
    print(f"❌ Database error: {e}")
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()

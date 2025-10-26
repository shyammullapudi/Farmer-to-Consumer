"""
Download eggs image and update products
"""

import requests
import mysql.connector
from pathlib import Path

# Direct image URL from Dreamstime
image_url = "https://thumbs.dreamstime.com/b/fresh-eggs-free-range-chickens-local-poultry-farm-sustainable-agriculture-close-up-brown-carton-370932505.jpg"
image_filename = "eggs.jpg"
media_path = r"C:\Users\HP\OneDrive\Desktop\FTC\FTC\media"
image_save_path = Path(media_path) / image_filename

try:
    # Download the image
    print(f"📥 Downloading eggs image from Dreamstime...")
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    response = requests.get(image_url, headers=headers, stream=True)
    response.raise_for_status()
    
    # Save the image
    with open(image_save_path, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)
    
    print(f"✅ Image saved to: {image_save_path}")
    
    # Update database
    print("\n🔄 Updating eggs products in database...")
    
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='ftc'
    )
    
    cursor = connection.cursor()
    
    # Update all egg products to use the new image
    cursor.execute("""
        UPDATE products_product 
        SET product_image = '/media/eggs.jpg'
        WHERE product_name LIKE '%Egg%'
    """)
    
    affected_rows = cursor.rowcount
    connection.commit()
    
    print(f"✅ Updated {affected_rows} egg products")
    
    # Show updated products
    cursor.execute("""
        SELECT product_id, product_name, product_price, product_image 
        FROM products_product 
        WHERE product_name LIKE '%Egg%'
    """)
    
    print("\n🥚 Updated Egg Products:")
    for row in cursor.fetchall():
        print(f"   {row[0]}. {row[1]} - ₹{row[2]}")
        print(f"      Image: {row[3]}")
    
    print("\n🎉 SUCCESS! Eggs image downloaded and products updated!")
    print("\n👉 Refresh your browser to see the new eggs image!")
    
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

"""
Download mutton image and update products
"""

import requests
import mysql.connector
from pathlib import Path

# Direct image URL from Globy
image_url = "https://api.globy.com/public/market/677bcfa00bea900045b3699a/photos/677bcfa10bea900045b369c0/677bcfa10bea900045b369c0_lg.webp"
image_filename = "mutton.jpg"
media_path = r"C:\Users\HP\OneDrive\Desktop\FTC\FTC\media"
image_save_path = Path(media_path) / image_filename

try:
    # Download the image
    print(f"📥 Downloading mutton image from Globy...")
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
    print("\n🔄 Updating mutton products in database...")
    
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='ftc'
    )
    
    cursor = connection.cursor()
    
    # Update all mutton products to use the new image
    cursor.execute("""
        UPDATE products_product 
        SET product_image = '/media/mutton.jpg'
        WHERE product_name LIKE '%Mutton%'
    """)
    
    affected_rows = cursor.rowcount
    connection.commit()
    
    print(f"✅ Updated {affected_rows} mutton products")
    
    # Show updated products
    cursor.execute("""
        SELECT product_id, product_name, product_price, product_image 
        FROM products_product 
        WHERE product_name LIKE '%Mutton%'
    """)
    
    print("\n🥩 Updated Mutton Products:")
    for row in cursor.fetchall():
        print(f"   {row[0]}. {row[1]} - ₹{row[2]}")
        print(f"      Image: {row[3]}")
    
    print("\n🎉 SUCCESS! Mutton image downloaded and products updated!")
    
    # Show summary of all meat & poultry products
    cursor.execute("""
        SELECT product_name, product_price, product_image 
        FROM products_product 
        WHERE product_type_id = 6
        ORDER BY product_name
    """)
    
    print("\n📦 All Meat & Poultry Products with Images:")
    for row in cursor.fetchall():
        image_name = row[2].split('/')[-1] if row[2] else 'No image'
        print(f"   • {row[0]} - ₹{row[1]} → {image_name}")
    
    print("\n👉 Refresh your browser to see all the new images!")
    print("   Products → Meat & Poultry → Beautiful product images! 🐔🥚🥩")
    
    cursor.close()
    connection.close()
    
except requests.exceptions.RequestException as e:
    print(f"❌ Error downloading image: {e}")
    print("   The image URL might require authentication or have restrictions.")
except mysql.connector.Error as e:
    print(f"❌ Database error: {e}")
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()

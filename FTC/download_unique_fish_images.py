import requests
import os

# Download unique Rohu fish image
rohu_url = "https://images.pexels.com/photos/7195133/pexels-photo-7195133.jpeg?auto=compress&cs=tinysrgb&w=800"
rohu_path = r"C:\Users\HP\OneDrive\Desktop\FTC\FTC\media\rohu-fish.jpg"

print("Downloading Rohu fish image...")
response = requests.get(rohu_url)
if response.status_code == 200:
    with open(rohu_path, 'wb') as f:
        f.write(response.content)
    print(f"✓ Rohu fish image saved: {rohu_path}")
else:
    print(f"✗ Failed to download Rohu fish image")

# Download unique Catla fish image
catla_url = "https://images.pexels.com/photos/15708395/pexels-photo-15708395.jpeg?auto=compress&cs=tinysrgb&w=800"
catla_path = r"C:\Users\HP\OneDrive\Desktop\FTC\FTC\media\catla-fish.jpg"

print("\nDownloading Catla fish image...")
response = requests.get(catla_url)
if response.status_code == 200:
    with open(catla_path, 'wb') as f:
        f.write(response.content)
    print(f"✓ Catla fish image saved: {catla_path}")
else:
    print(f"✗ Failed to download Catla fish image")

# Update database
import mysql.connector
conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='',
    database='ftc'
)
cursor = conn.cursor()

print("\nUpdating database...")
cursor.execute("UPDATE products_product SET product_image = '/uploads/rohu-fish.jpg' WHERE product_name LIKE '%Rohu%'")
print(f"✓ Updated Rohu fish products: {cursor.rowcount}")

cursor.execute("UPDATE products_product SET product_image = '/uploads/catla-fish.jpg' WHERE product_name LIKE '%Catla%'")
print(f"✓ Updated Catla fish products: {cursor.rowcount}")

conn.commit()
cursor.close()
conn.close()

print("\n✅ All fish images updated successfully!")

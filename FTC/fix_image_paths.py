import mysql.connector

# Connect to database
conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='',
    database='ftc'
)
cursor = conn.cursor()

# Check current paths
print("Current image paths:")
cursor.execute("SELECT product_id, product_name, product_image FROM products_product WHERE product_type_id IN (5, 6)")
results = cursor.fetchall()
for row in results:
    print(f"ID: {row[0]}, Name: {row[1]}, Image: {row[2]}")

# Update paths to use /uploads/ instead of /media/
print("\nUpdating image paths...")
cursor.execute("""
    UPDATE products_product 
    SET product_image = REPLACE(product_image, '/media/', '/uploads/')
    WHERE product_type_id IN (5, 6)
""")
conn.commit()

# Verify updates
print("\nUpdated image paths:")
cursor.execute("SELECT product_id, product_name, product_image FROM products_product WHERE product_type_id IN (5, 6)")
results = cursor.fetchall()
for row in results:
    print(f"ID: {row[0]}, Name: {row[1]}, Image: {row[2]}")

print(f"\nTotal products updated: {cursor.rowcount}")

cursor.close()
conn.close()

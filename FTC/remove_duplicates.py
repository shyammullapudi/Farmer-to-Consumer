import mysql.connector

# Connect to database
conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='',
    database='ftc'
)
cursor = conn.cursor()

# Find duplicate products (same name and type)
print("Finding duplicate products...")
cursor.execute("""
    SELECT product_name, product_type_id, COUNT(*) as count, GROUP_CONCAT(product_id ORDER BY product_id) as ids
    FROM products_product
    WHERE product_type_id IN (5, 6)
    GROUP BY product_name, product_type_id
    HAVING COUNT(*) > 1
""")
duplicates = cursor.fetchall()

print("\nDuplicate products found:")
for row in duplicates:
    print(f"Name: {row[0]}, Type: {row[1]}, Count: {row[2]}, IDs: {row[3]}")

# For each duplicate, keep the first one and delete the rest
if duplicates:
    print("\nRemoving duplicates (keeping first occurrence)...")
    for row in duplicates:
        ids = row[3].split(',')
        # Keep first ID, delete the rest
        ids_to_delete = ids[1:]  # All IDs except the first
        for id_to_delete in ids_to_delete:
            cursor.execute("DELETE FROM products_product WHERE product_id = %s", (id_to_delete,))
            print(f"Deleted product ID: {id_to_delete}")
    
    conn.commit()
    print(f"\nTotal duplicate products removed: {len([id for row in duplicates for id in row[3].split(',')[1:]])}")
else:
    print("\nNo duplicates found!")

# Show remaining products
print("\nRemaining Aquaculture & Meat products:")
cursor.execute("""
    SELECT product_id, product_name, product_type_id, product_price, product_image 
    FROM products_product 
    WHERE product_type_id IN (5, 6)
    ORDER BY product_type_id, product_name
""")
results = cursor.fetchall()
for row in results:
    print(f"ID: {row[0]}, Name: {row[1]}, Type: {row[2]}, Price: ₹{row[3]}, Image: {row[4]}")

print(f"\nTotal products remaining: {len(results)}")

cursor.close()
conn.close()

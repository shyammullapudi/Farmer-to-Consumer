import mysql.connector

conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='',
    database='ftc'
)
cursor = conn.cursor()

print("="*70)
print("FINAL PRODUCT SUMMARY - AQUACULTURE & MEAT")
print("="*70)

cursor.execute("""
    SELECT product_id, product_name, product_price, product_image, type_name
    FROM products_product p, type t
    WHERE p.product_type_id = t.type_id
    AND p.product_type_id IN (5, 6)
    ORDER BY t.type_name, p.product_name
""")
results = cursor.fetchall()

current_type = None
for row in results:
    type_name = row[4]
    if current_type != type_name:
        current_type = type_name
        print(f"\n📦 {type_name.upper()}")
        print("-" * 70)
    
    print(f"  {row[0]:2d}. {row[1]:<35} ₹{row[2]:<6} {row[3]}")

print("\n" + "="*70)
print(f"TOTAL UNIQUE PRODUCTS: {len(results)}")
print("="*70)

# Check for actual duplicates by name
print("\n🔍 Checking for duplicate product names...")
cursor.execute("""
    SELECT product_name, COUNT(*) as count
    FROM products_product
    WHERE product_type_id IN (5, 6)
    GROUP BY product_name
    HAVING COUNT(*) > 1
""")
duplicates = cursor.fetchall()

if duplicates:
    print("⚠️  DUPLICATES FOUND:")
    for dup in duplicates:
        print(f"   - {dup[0]}: {dup[1]} times")
else:
    print("✅ No duplicate product names found!")

cursor.close()
conn.close()

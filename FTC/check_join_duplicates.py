import mysql.connector

# Connect to database
conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='',
    database='ftc'
)
cursor = conn.cursor()

# Check the actual products with the JOIN used in the view
print("Products from the JOIN query (as used in the view):")
cursor.execute("""
    SELECT p.product_id, p.product_name, p.product_type_id, t.type_name, c.company_name, p.product_image
    FROM products_product p, company c, type t 
    WHERE c.company_id = p.product_company_id 
    AND t.type_id = p.product_type_id 
    AND p.product_type_id IN (5, 6)
    ORDER BY p.product_id
""")
results = cursor.fetchall()
print(f"Total rows returned: {len(results)}\n")
for row in results:
    print(f"ID: {row[0]}, Name: {row[1]}, Type: {row[3]}, Company: {row[4]}, Image: {row[5]}")

# Check if there are multiple companies causing duplicates
print("\n\nChecking companies:")
cursor.execute("SELECT company_id, company_name FROM company")
companies = cursor.fetchall()
for c in companies:
    print(f"Company ID: {c[0]}, Name: {c[1]}")

# Check if products have valid company IDs
print("\n\nChecking product company assignments:")
cursor.execute("""
    SELECT product_id, product_name, product_company_id 
    FROM products_product 
    WHERE product_type_id IN (5, 6)
    ORDER BY product_id
""")
products = cursor.fetchall()
for p in products:
    print(f"Product ID: {p[0]}, Name: {p[1]}, Company ID: {p[2]}")

cursor.close()
conn.close()

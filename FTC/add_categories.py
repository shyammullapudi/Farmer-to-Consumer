"""
Quick script to add Aquaculture and Meat categories to FTC database
Run this from the FTC project directory: python add_categories.py
"""

import mysql.connector

# Database connection
try:
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='',  # XAMPP default has no password
        database='ftc'
    )
    
    cursor = connection.cursor()
    
    # Check existing categories
    print("📋 Current Categories:")
    cursor.execute("SELECT type_id, type_name FROM type ORDER BY type_id")
    for row in cursor.fetchall():
        print(f"  {row[0]}. {row[1]}")
    
    print("\n🔄 Adding new categories...")
    
    # Add Aquaculture category
    cursor.execute("""
        INSERT INTO type (type_name, type_description) 
        VALUES ('Aquaculture', 'Fresh Fish, Prawns & Crabs from local fish farms')
    """)
    print("✅ Added: Aquaculture")
    
    # Add Meat & Poultry category
    cursor.execute("""
        INSERT INTO type (type_name, type_description) 
        VALUES ('Meat & Poultry', 'Fresh Chicken, Mutton & Eggs from local farms')
    """)
    print("✅ Added: Meat & Poultry")
    
    # Commit changes
    connection.commit()
    
    # Show updated list
    print("\n📋 Updated Categories:")
    cursor.execute("SELECT type_id, type_name FROM type ORDER BY type_id")
    for row in cursor.fetchall():
        print(f"  {row[0]}. {row[1]}")
    
    print("\n🎉 Success! Categories added to database!")
    print("👉 Refresh your website to see the new categories in the Products dropdown.")
    
except mysql.connector.Error as error:
    print(f"❌ Error: {error}")
    print("\n💡 Make sure:")
    print("   - XAMPP is running")
    print("   - MySQL service is started")
    print("   - Database 'ftc' exists")
    
finally:
    if connection.is_connected():
        cursor.close()
        connection.close()
        print("\n✅ Database connection closed.")

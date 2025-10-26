"""
Fix and add categories to FTC database
"""

import mysql.connector

try:
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='ftc'
    )
    
    cursor = connection.cursor()
    
    # Check current max ID
    cursor.execute("SELECT MAX(type_id) FROM type")
    max_id = cursor.fetchone()[0] or 0
    next_id = max_id + 1
    
    print("📋 Current Categories:")
    cursor.execute("SELECT type_id, type_name FROM type ORDER BY type_id")
    for row in cursor.fetchall():
        print(f"  {row[0]}. {row[1]}")
    
    print(f"\n🔄 Adding new categories (starting from ID {next_id})...")
    
    # Add Aquaculture category with explicit ID
    cursor.execute(f"""
        INSERT INTO type (type_id, type_name, type_description) 
        VALUES ({next_id}, 'Aquaculture', 'Fresh Fish, Prawns & Crabs from local fish farms')
    """)
    print(f"✅ Added: {next_id}. Aquaculture")
    next_id += 1
    
    # Add Meat & Poultry category with explicit ID
    cursor.execute(f"""
        INSERT INTO type (type_id, type_name, type_description) 
        VALUES ({next_id}, 'Meat & Poultry', 'Fresh Chicken, Mutton & Eggs from local farms')
    """)
    print(f"✅ Added: {next_id}. Meat & Poultry")
    
    # Commit changes
    connection.commit()
    
    # Show updated list
    print("\n📋 Updated Categories:")
    cursor.execute("SELECT type_id, type_name FROM type ORDER BY type_id")
    for row in cursor.fetchall():
        print(f"  {row[0]}. {row[1]}")
    
    print("\n🎉 SUCCESS! Categories added to database!")
    print("\n👉 Next steps:")
    print("   1. Refresh your browser (Ctrl + F5)")
    print("   2. Check Products dropdown - you should see:")
    print("      • Aquaculture")
    print("      • Meat & Poultry")
    print("   3. Add products for these categories via Admin panel")
    
except mysql.connector.Error as error:
    print(f"❌ Database Error: {error}")
    print("\n💡 Troubleshooting:")
    print("   - Open XAMPP Control Panel")
    print("   - Make sure MySQL is running (green)")
    print("   - Try: http://localhost/phpmyadmin")
    
except Exception as e:
    print(f"❌ Error: {e}")
    
finally:
    if connection.is_connected():
        cursor.close()
        connection.close()
        print("\n✅ Database connection closed.")

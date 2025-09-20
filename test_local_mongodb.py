#!/usr/bin/env python3
"""
Local MongoDB Connection Test Script
Tests connection to local MongoDB instance at mongodb://localhost:27017
"""

import pymongo
from pymongo import MongoClient
import json
from datetime import datetime
import sys

# Local MongoDB Connection String
MONGODB_URI = "mongodb://localhost:27017"
DATABASE_NAME = "doorlock_system"
COLLECTION_STUDENTS = "students"
COLLECTION_LOGS = "access_logs"
COLLECTION_UNIFORM_RULES = "uniform_rules"

def test_connection():
    """Test local MongoDB connection"""
    print("🔍 Testing Local MongoDB Connection...")
    print("=" * 50)
    
    print(f"📡 Connection String: {MONGODB_URI}")
    print(f"🏠 Host: localhost")
    print(f"🔌 Port: 27017")
    print()
    
    try:
        # Connect to local MongoDB
        print("📡 Connecting to local MongoDB...")
        client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)
        
        # Test connection
        print("🔌 Testing connection...")
        client.admin.command('ping')
        print("✅ Connection successful!")
        
        # Get database and collections
        print("📊 Accessing database...")
        db = client[DATABASE_NAME]
        students_collection = db[COLLECTION_STUDENTS]
        logs_collection = db[COLLECTION_LOGS]
        rules_collection = db[COLLECTION_UNIFORM_RULES]
        
        print(f"✅ Database '{DATABASE_NAME}' accessed successfully!")
        print(f"✅ Collection '{COLLECTION_STUDENTS}' ready!")
        print(f"✅ Collection '{COLLECTION_LOGS}' ready!")
        print(f"✅ Collection '{COLLECTION_UNIFORM_RULES}' ready!")
        
        # Test basic operations
        print("\n🧪 Testing basic operations...")
        
        # Test insert
        test_student = {
            'roll_number': 'TEST001',
            'name': 'Test Student',
            'course': 'Test Course',
            'branch': 'Test Branch',
            'section': 'T',
            'status': 'Active',
            'added_date': datetime.now().isoformat(),
            'image_path': None
        }
        
        # Insert test student
        result = students_collection.insert_one(test_student)
        print(f"✅ Insert test: {result.inserted_id}")
        
        # Test find
        found_student = students_collection.find_one({'roll_number': 'TEST001'})
        if found_student:
            print(f"✅ Find test: Student found - {found_student['name']}")
        
        # Test update
        update_result = students_collection.update_one(
            {'roll_number': 'TEST001'},
            {'$set': {'status': 'Inactive'}}
        )
        print(f"✅ Update test: {update_result.modified_count} document(s) modified")
        
        # Test delete
        delete_result = students_collection.delete_one({'roll_number': 'TEST001'})
        print(f"✅ Delete test: {delete_result.deleted_count} document(s) deleted")
        
        # Test access log insert
        test_log = {
            'timestamp': datetime.now().isoformat(),
            'student_id': 'TEST001',
            'student_name': 'Test Student',
            'access_granted': True,
            'face_confidence': 0.85,
            'uniform_compliance': 0.9,
            'device_id': 'TEST_DEVICE',
            'denial_reason': None
        }
        
        log_result = logs_collection.insert_one(test_log)
        print(f"✅ Log insert test: {log_result.inserted_id}")
        
        # Clean up test log
        logs_collection.delete_one({'_id': log_result.inserted_id})
        print("✅ Test log cleaned up")
        
        print("\n🎉 All MongoDB operations tested successfully!")
        print("✅ Your local MongoDB connection is working perfectly!")
        
        return True, client, db, students_collection, logs_collection, rules_collection
        
    except pymongo.errors.ServerSelectionTimeoutError:
        print("❌ Connection failed: MongoDB server is not running")
        print("\n🔧 MongoDB Installation & Setup Instructions:")
        print("=" * 60)
        print("1. Download MongoDB Community Server from:")
        print("   https://www.mongodb.com/try/download/community")
        print("2. Install MongoDB with default settings")
        print("3. Start MongoDB service:")
        print("   - Windows: Run 'net start MongoDB' as Administrator")
        print("   - Or start 'MongoDB Compass' application")
        print("4. Verify installation:")
        print("   - Open Command Prompt")
        print("   - Run: mongod --version")
        print("5. Start MongoDB daemon:")
        print("   - Run: mongod")
        print("   - Or use: mongod --dbpath C:\\data\\db")
        print("\n📝 Alternative: Use MongoDB Atlas (Cloud) instead")
        print("   Run: python test_mongodb_connection.py")
        return False, None, None, None, None, None
        
    except pymongo.errors.ConnectionFailure:
        print("❌ Connection failed: Cannot connect to MongoDB")
        print("\n🔧 Troubleshooting tips:")
        print("1. Make sure MongoDB is installed")
        print("2. Start MongoDB service: net start MongoDB")
        print("3. Check if port 27017 is available")
        print("4. Try running: mongod --dbpath C:\\data\\db")
        return False, None, None, None, None, None
        
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        print("\n🔧 Troubleshooting tips:")
        print("1. Check if MongoDB is running on port 27017")
        print("2. Verify MongoDB installation")
        print("3. Check firewall settings")
        print("4. Try restarting MongoDB service")
        return False, None, None, None, None, None

def show_database_info(client, db):
    """Show database information"""
    if not client or not db:
        return
    
    print("\n📊 Database Information:")
    print("=" * 30)
    
    try:
        # List all collections
        collections = db.list_collection_names()
        print(f"Collections: {', '.join(collections)}")
        
        # Show collection stats
        for collection_name in collections:
            collection = db[collection_name]
            count = collection.count_documents({})
            print(f"  - {collection_name}: {count} documents")
        
        # Show database stats
        stats = db.command("dbStats")
        print(f"\nDatabase Size: {stats['dataSize']} bytes")
        print(f"Storage Size: {stats['storageSize']} bytes")
        print(f"Index Size: {stats['indexSize']} bytes")
        
    except Exception as e:
        print(f"Error getting database info: {e}")

def create_sample_data():
    """Create sample data for testing"""
    try:
        client = MongoClient(MONGODB_URI)
        db = client[DATABASE_NAME]
        
        # Create students collection with sample data
        students_collection = db[COLLECTION_STUDENTS]
        
        sample_students = [
            {
                'roll_number': '230101120270',
                'name': 'Prince Kumar',
                'course': 'B.Tech',
                'branch': 'Computer Science',
                'section': 'A',
                'status': 'Active',
                'added_date': datetime.now().isoformat(),
                'image_path': 'dataset/faces/230101120270_prince_kumar.jpg'
            },
            {
                'roll_number': '230101120293',
                'name': 'Deepak Kumar',
                'course': 'B.Tech',
                'branch': 'Computer Science',
                'section': 'A',
                'status': 'Active',
                'added_date': datetime.now().isoformat(),
                'image_path': 'dataset/faces/230101120293_Deepak_Kumar.jpg'
            },
            {
                'roll_number': '230101150017',
                'name': 'Anand Kumar',
                'course': 'B.Tech',
                'branch': 'Computer Science',
                'section': 'A',
                'status': 'Active',
                'added_date': datetime.now().isoformat(),
                'image_path': 'dataset/faces/230101150017_Anand_Kumar.jpg'
            }
        ]
        
        # Insert sample students
        for student in sample_students:
            existing = students_collection.find_one({'roll_number': student['roll_number']})
            if not existing:
                students_collection.insert_one(student)
                print(f"✅ Added student: {student['name']}")
        
        # Create uniform rules collection
        rules_collection = db[COLLECTION_UNIFORM_RULES]
        
        uniform_rules = {
            'required_items': ['student_id_card', 'shirt'],
            'optional_items': ['trousers', 'shoes', 'belt', 'socks', 'tie', 'blazer', 'sweater', 'cap', 'badge'],
            'color_rules': {
                'student_id_card': ['white', 'light_blue', 'cream'],
                'shirt': ['white', 'light_blue', 'cream'],
                'trousers': ['black', 'dark_blue', 'dark_grey', 'khaki'],
                'shoes': ['black', 'dark_brown'],
                'belt': ['black', 'dark_brown'],
                'socks': ['white', 'black', 'dark_blue'],
                'tie': ['red', 'blue', 'green', 'maroon'],
                'blazer': ['dark_blue', 'black', 'grey']
            },
            'confidence_threshold': 0.5,
            'last_updated': datetime.now().isoformat()
        }
        
        # Update or insert uniform rules
        rules_collection.replace_one({}, uniform_rules, upsert=True)
        print("✅ Uniform rules configured")
        
        print("\n🎯 Sample data created successfully!")
        
        client.close()
        return True
        
    except Exception as e:
        print(f"❌ Error creating sample data: {e}")
        return False

def main():
    """Main function"""
    print("🚀 Local MongoDB Connection Test")
    print("=" * 50)
    
    # Test connection
    success, client, db, students_collection, logs_collection, rules_collection = test_connection()
    
    if success:
        # Show database information
        show_database_info(client, db)
        
        # Ask if user wants to create sample data
        create_sample = input("\n📝 Create sample data? (y/n): ").lower().strip()
        if create_sample == 'y':
            create_sample_data()
        
        print("\n🎯 Next Steps:")
        print("1. Run the PC Detection System: python -m streamlit run pc_detection_system.py")
        print("2. Or use the launcher: .\\launch_system.bat")
        print("3. Choose option 2 for PC-Based Detection")
        
        # Close connection
        if client:
            client.close()
            print("\n🔌 MongoDB connection closed")
    else:
        print("\n❌ Please install and start MongoDB before proceeding")
        print("Follow the installation instructions above")

if __name__ == "__main__":
    main()



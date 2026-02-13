#!/usr/bin/env python3
"""
MySQL Database Verification Script for Smart Diet Planner.
Reads connection parameters from a .env file.
Checks if the database exists and if all required tables are present.
"""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error

# Load environment variables from .env file
env_path = Path('.') / '.env'
load_dotenv(dotenv_path=env_path)

# ------------------------------
# 1. Database configuration from environment
# ------------------------------
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'database': os.getenv('DB_DATABASE', 'smart_diet'),
    'port': int(os.getenv('DB_PORT', 3306))
}

# ------------------------------
# 2. Test connection and database existence
# ------------------------------
def check_database():
    """Return True if the database exists, otherwise False."""
    try:
        # Connect without specifying a database
        conn = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password'],
            port=DB_CONFIG['port']
        )
        cursor = conn.cursor()
        cursor.execute(f"SHOW DATABASES LIKE '{DB_CONFIG['database']}'")
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result is not None
    except Error as e:
        print(f"❌ MySQL connection error: {e}", file=sys.stderr)
        return False

# ------------------------------
# 3. Check if required tables exist
# ------------------------------
REQUIRED_TABLES = ['users', 'recommendations', 'weight_logs']

def check_tables():
    """Return a dict with table names and their existence status."""
    table_status = {}
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        for table in REQUIRED_TABLES:
            cursor.execute(f"""
                SELECT COUNT(*)
                FROM information_schema.tables
                WHERE table_schema = '{DB_CONFIG['database']}'
                AND table_name = '{table}'
            """)
            exists = cursor.fetchone()[0] == 1
            table_status[table] = exists
        cursor.close()
        conn.close()
    except Error as e:
        print(f"❌ Could not check tables: {e}", file=sys.stderr)
        for table in REQUIRED_TABLES:
            table_status[table] = False
    return table_status

# ------------------------------
# 4. Main execution
# ------------------------------
def main():
    print("\n🔍 Verifying MySQL database setup for Smart Diet Planner...\n")

    # Step 1: Check if database exists
    db_exists = check_database()
    if db_exists:
        print(f"✅ Database '{DB_CONFIG['database']}' exists.")
    else:
        print(f"❌ Database '{DB_CONFIG['database']}' does NOT exist.")
        print("   Please create it using:  CREATE DATABASE smart_diet;")
        print("   Or run the setup_database.py script.")
        sys.exit(1)

    # Step 2: Check if all tables exist
    print("\n📋 Checking required tables...")
    table_status = check_tables()
    all_tables_ok = True
    for table, exists in table_status.items():
        if exists:
            print(f"   ✅ Table '{table}' exists.")
        else:
            print(f"   ❌ Table '{table}' is missing.")
            all_tables_ok = False

    if all_tables_ok:
        print("\n✅ All tables are present. Your database is ready!")
    else:
        print("\n⚠️  Some tables are missing. Please run setup_database.py or schema.sql to create them.")
        sys.exit(1)

if __name__ == '__main__':
    main()
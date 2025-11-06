def create_connection():
    """
    Create a connection to MySQL database
    """
    try:
        connection = mysql.connector.connect(
            host='localhost',          # Your MySQL host
            user='root',               # Your MySQL username
            password='your_password',  # Your MySQL password
            database='mydatabase'      # Your database name
        )
        
        if connection.is_connected():
            db_info = connection.get_server_info()
            print(f"Successfully connected to MySQL Server version {db_info}")
        
        return connection
    
    except Error as e:
        print(f"Error while connecting to MySQL: {e}")
        return None

def create_table(connection):
    """
    Create a simple table in the database
    """
    try:
        cursor = connection.cursor()
        
        create_table_query = """
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            email VARCHAR(255) NOT NULL,
            age INT
        )
        """
        
        cursor.execute(create_table_query)
        connection.commit()
        print("Table 'users' created successfully")
        cursor.close()
    
    except Error as e:
        print(f"Error creating table: {e}")

def get_user_input():
    """
    Get user input from terminal
    """
    print("=" * 40)
    print("Enter User Information")
    print("=" * 40)
    
    name = input("Enter name: ").strip()
    
    # Validate age input
    while True:
        try:
            age = int(input("Enter age: "))
            break
        except ValueError:
            print("Please enter a valid number for age")
    
    address = input("Enter address: ").strip()
    
    return name, age, address

def insert_user_data(connection, name, age, address):
    # ... (This is almost identical to our old insert_data function) ...
    try:
        cursor = connection.cursor()
        
        insert_query = "INSERT INTO users (name, age, address) VALUES (%s, %s, %s)"
        user_data = (name, age, address)
        
        cursor.execute(insert_query, user_data)
        connection.commit()
        print(f"\n✓ Record inserted successfully for {name}\n")
        cursor.close()
    
    except Error as e:
        print(f"Error inserting data: {e}")

def retrieve_data(connection):
    # ... (execute query is the same) ...
    cursor.execute("SELECT * FROM users")
    records = cursor.fetchall()
    
    if records:
        print("\n" + "=" * 60)
        print("All Users in Database")
        print("=" * 60)
        for record in records:
            print(f"ID: {record[0]}")
            print(f"  Name: {record[1]}")
            print(f"  Age: {record[2]}")
            print(f"  Address: {record[3]}")
            print("-" * 60)
    else:
        print("\n No users found in database\n")
    
        cursor.close()
    except Error as e:
    print(f"Error retrieve data: {e}")
    # ... (try/except is the same)


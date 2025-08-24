"""
models.py - Database models and operations for Contact Address Book
"""

import psycopg2
import os
from datetime import datetime
from typing import List, Dict, Optional, Tuple


class DatabaseConnection:
    """Database connection manager"""
    
    def __init__(self):
        self.host = os.environ.get('DB_HOST', 'postgres-db')
        self.database = os.environ.get('DB_NAME', 'contacts')
        self.user = os.environ.get('DB_USER', 'postgres')
        self.password = os.environ.get('DB_PASS', 'password')
    
    def get_connection(self):
        """Get database connection"""
        return psycopg2.connect(
            host=self.host,
            database=self.database,
            user=self.user,
            password=self.password
        )


class Contact:
    """Contact model for database operations"""
    
    def __init__(self):
        self.db = DatabaseConnection()
    
    def create_table(self):
        """Create contacts table if it doesn't exist"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS contacts (
                id SERIAL PRIMARY KEY,
                first_name VARCHAR(100) NOT NULL,
                last_name VARCHAR(100) NOT NULL,
                email VARCHAR(255) UNIQUE,
                phone VARCHAR(20),
                address TEXT,
                city VARCHAR(100),
                state VARCHAR(100),
                zip_code VARCHAR(20),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        cursor.close()
        conn.close()
    
    def create(self, contact_data: Dict) -> Tuple[bool, str]:
        """
        Create a new contact
        
        Args:
            contact_data: Dictionary containing contact information
            
        Returns:
            Tuple of (success: bool, message: str)
        """
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO contacts (first_name, last_name, email, phone, address, city, state, zip_code)
                VALUES (%(first_name)s, %(last_name)s, %(email)s, %(phone)s, %(address)s, %(city)s, %(state)s, %(zip_code)s)
            ''', contact_data)
            conn.commit()
            return True, "Contact created successfully!"
        
        except psycopg2.IntegrityError:
            conn.rollback()
            return False, "Email already exists!"
        
        except Exception as e:
            conn.rollback()
            return False, f"Error creating contact: {str(e)}"
        
        finally:
            cursor.close()
            conn.close()
    
    def get_all(self) -> List[Tuple]:
        """
        Get all contacts ordered by last name, first name
        
        Returns:
            List of contact tuples
        """
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT * FROM contacts ORDER BY last_name, first_name')
            contacts = cursor.fetchall()
            return contacts
        
        except Exception as e:
            print(f"Error fetching contacts: {str(e)}")
            return []
        
        finally:
            cursor.close()
            conn.close()
    
    def get_by_id(self, contact_id: int) -> Optional[Tuple]:
        """
        Get a specific contact by ID
        
        Args:
            contact_id: The contact ID to retrieve
            
        Returns:
            Contact tuple or None if not found
        """
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT * FROM contacts WHERE id = %s', (contact_id,))
            contact = cursor.fetchone()
            return contact
        
        except Exception as e:
            print(f"Error fetching contact: {str(e)}")
            return None
        
        finally:
            cursor.close()
            conn.close()
    
    def update(self, contact_id: int, contact_data: Dict) -> Tuple[bool, str]:
        """
        Update an existing contact
        
        Args:
            contact_id: The contact ID to update
            contact_data: Dictionary containing updated contact information
            
        Returns:
            Tuple of (success: bool, message: str)
        """
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                UPDATE contacts 
                SET first_name=%(first_name)s, last_name=%(last_name)s, email=%(email)s, 
                    phone=%(phone)s, address=%(address)s, city=%(city)s, state=%(state)s, 
                    zip_code=%(zip_code)s, updated_at=CURRENT_TIMESTAMP
                WHERE id=%(id)s
            ''', {**contact_data, 'id': contact_id})
            
            if cursor.rowcount == 0:
                return False, "Contact not found!"
            
            conn.commit()
            return True, "Contact updated successfully!"
        
        except psycopg2.IntegrityError:
            conn.rollback()
            return False, "Email already exists!"
        
        except Exception as e:
            conn.rollback()
            return False, f"Error updating contact: {str(e)}"
        
        finally:
            cursor.close()
            conn.close()
    
    def delete(self, contact_id: int) -> Tuple[bool, str]:
        """
        Delete a contact
        
        Args:
            contact_id: The contact ID to delete
            
        Returns:
            Tuple of (success: bool, message: str)
        """
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('DELETE FROM contacts WHERE id = %s', (contact_id,))
            
            if cursor.rowcount == 0:
                return False, "Contact not found!"
            
            conn.commit()
            return True, "Contact deleted successfully!"
        
        except Exception as e:
            conn.rollback()
            return False, f"Error deleting contact: {str(e)}"
        
        finally:
            cursor.close()
            conn.close()
    
    def search(self, search_term: str) -> List[Tuple]:
        """
        Search contacts by name, email, or phone
        
        Args:
            search_term: The term to search for
            
        Returns:
            List of matching contact tuples
        """
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            search_pattern = f'%{search_term}%'
            cursor.execute('''
                SELECT * FROM contacts 
                WHERE first_name ILIKE %s OR last_name ILIKE %s OR email ILIKE %s OR phone ILIKE %s
                ORDER BY last_name, first_name
            ''', (search_pattern, search_pattern, search_pattern, search_pattern))
            
            contacts = cursor.fetchall()
            return contacts
        
        except Exception as e:
            print(f"Error searching contacts: {str(e)}")
            return []
        
        finally:
            cursor.close()
            conn.close()
    
    def get_contact_count(self) -> int:
        """
        Get total number of contacts
        
        Returns:
            Number of contacts in database
        """
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT COUNT(*) FROM contacts')
            count = cursor.fetchone()[0]
            return count
        
        except Exception as e:
            print(f"Error counting contacts: {str(e)}")
            return 0
        
        finally:
            cursor.close()
            conn.close()
    
    def validate_contact_data(self, data: Dict) -> Tuple[bool, str]:
        """
        Validate contact data before database operations
        
        Args:
            data: Dictionary containing contact data
            
        Returns:
            Tuple of (is_valid: bool, error_message: str)
        """
        # Required fields
        if not data.get('first_name', '').strip():
            return False, "First name is required"
        
        if not data.get('last_name', '').strip():
            return False, "Last name is required"
        
        # Email validation (if provided)
        email = data.get('email', '').strip()
        if email and '@' not in email:
            return False, "Please enter a valid email address"
        
        # Phone validation (basic check if provided)
        phone = data.get('phone', '').strip()
        if phone and len(phone) < 10:
            return False, "Please enter a valid phone number"
        
        return True, ""
    
    def get_contacts_by_city(self, city: str) -> List[Tuple]:
        """
        Get contacts by city
        
        Args:
            city: City name to filter by
            
        Returns:
            List of contact tuples from the specified city
        """
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT * FROM contacts 
                WHERE city ILIKE %s
                ORDER BY last_name, first_name
            ''', (f'%{city}%',))
            
            contacts = cursor.fetchall()
            return contacts
        
        except Exception as e:
            print(f"Error fetching contacts by city: {str(e)}")
            return []
        
        finally:
            cursor.close()
            conn.close()
    
    def get_contacts_by_state(self, state: str) -> List[Tuple]:
        """
        Get contacts by state
        
        Args:
            state: State name to filter by
            
        Returns:
            List of contact tuples from the specified state
        """
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT * FROM contacts 
                WHERE state ILIKE %s
                ORDER BY last_name, first_name
            ''', (f'%{state}%',))
            
            contacts = cursor.fetchall()
            return contacts
        
        except Exception as e:
            print(f"Error fetching contacts by state: {str(e)}")
            return []
        
        finally:
            cursor.close()
            conn.close()
"""
Database Module for To-Do List Application
Handles all SQLite database operations (CRUD)
"""

import sqlite3
from datetime import datetime


class Database:
    """Manages SQLite database operations for tasks"""
    
    def __init__(self, db_name="todo_list.db"):
        """
        Initialize database connection and create table if not exists
        
        Args:
            db_name (str): Name of the SQLite database file
        """
        self.db_name = db_name
        self.create_table()
    
    def get_connection(self):
        """Create and return a database connections """
        return sqlite3.connect(self.db_name)
    
    def create_table(self):
        """Create tasks table if it does not exist"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT,
                    deadline DATE NOT NULL,
                    status TEXT DEFAULT 'Pending'
                )
            ''')
            
            conn.commit()
            conn.close()
            print("Database initialized successfully")
        except Exception as e:
            print(f"Error creating table: {e}")
    
    def add_task(self, title, description, deadline, status="Pending"):
        """
        Add a new task to the database
        
        Args:
            title (str): Task title
            description (str): Task description
            deadline (str): Task deadline in YYYY-MM-DD format
            status (str): Task status (Pending/Done)
        
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO tasks (title, description, deadline, status)
                VALUES (?, ?, ?, ?)
            ''', (title, description, deadline, status))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error adding task: {e}")
            return False
    
    def get_all_tasks(self):
        """
        Retrieve all tasks from the database
        
        Returns:
            list: List of tuples containing task data
        """
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM tasks ORDER BY deadline ASC')
            tasks = cursor.fetchall()
            
            conn.close()
            return tasks
        except Exception as e:
            print(f"Error fetching tasks: {e}")
            return []
    
    def update_task(self, task_id, title, description, deadline, status):
        """
        Update an existing task
        
        Args:
            task_id (int): ID of the task to update
            title (str): Updated task title
            description (str): Updated task description
            deadline (str): Updated deadline
            status (str): Updated status
        
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                UPDATE tasks
                SET title = ?, description = ?, deadline = ?, status = ?
                WHERE id = ?
            ''', (title, description, deadline, status, task_id))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error updating task: {e}")
            return False
    
    def delete_task(self, task_id):
        """
        Delete a task from the database
        
        Args:
            task_id (int): ID of the task to delete
        
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error deleting task: {e}")
            return False
    
    def search_tasks(self, search_term):
        """
        Search tasks by title
        
        Args:
            search_term (str): Term to search for in task titles
        
        Returns:
            list: List of matching tasks
        """
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT * FROM tasks 
                WHERE title LIKE ? 
                ORDER BY deadline ASC
            ''', (f'%{search_term}%',))
            
            tasks = cursor.fetchall()
            conn.close()
            return tasks
        except Exception as e:
            print(f"Error searching tasks: {e}")
            return []
    
    def get_overdue_tasks(self):
        """
        Get all tasks that are overdue and still pending
        
        Returns:
            list: List of overdue tasks
        """
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            today = datetime.now().strftime('%Y-%m-%d')
            
            cursor.execute('''
                SELECT * FROM tasks 
                WHERE deadline < ? AND status = 'Pending'
                ORDER BY deadline ASC
            ''', (today,))
            
            tasks = cursor.fetchall()
            conn.close()
            return tasks
        except Exception as e:
            print(f"Error fetching overdue tasks: {e}")
            return []

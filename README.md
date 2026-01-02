# 📝 To-Do List Manager

A complete desktop application for managing tasks with a clean GUI, built using Python, Tkinter, and SQLite.

## 🌟 Features

- ✅ **Add Tasks** - Create new tasks with title, description, deadline, and status
- ✏️ **Update Tasks** - Edit existing tasks with all fields editable
- 🗑️ **Delete Tasks** - Remove tasks with confirmation dialog
- 📊 **Task List View** - Display all tasks in a table format
- 🔍 **Search Functionality** - Search tasks by title
- ⏰ **Deadline Reminders** - Overdue tasks highlighted in red
- 🚨 **Popup Alerts** - Automatic alert on startup for overdue tasks
- 💾 **Persistent Storage** - SQLite database stores all tasks
- 🔄 **Auto-Sort** - Tasks automatically sorted by deadline
- 🎨 **Light Color Theme** - Clean and modern UI design

## 📋 Requirements

- Python 3.6 or higher
- Built-in libraries only (no external dependencies):
  - `tkinter` - GUI framework
  - `sqlite3` - Database management
  - `datetime` - Date handling

## 📁 Project Structure

```
to-do list project/
│
├── main.py              # Entry point - Run this file
├── database.py          # SQLite database operations (CRUD)
├── ui.py                # Tkinter GUI components
├── requirements.txt     # Project dependencies (none required)
├── README.md            # This file
└── todo_list.db         # SQLite database (auto-created on first run)
```

## 🚀 How to Run

### Step 1: Verify Python Installation
Make sure Python 3.6+ is installed:
```bash
python --version
```

### Step 2: Navigate to Project Directory
```bash
cd "c:\Users\ASUS\Documents\to-do list project"
```

### Step 3: Run the Application
```bash
python main.py
```

That's it! The database will be created automatically on the first run.

## 📖 How to Use

### Adding a Task
1. Enter task **Title** (required)
2. Enter **Description** (optional)
3. Enter **Deadline** in `YYYY-MM-DD` format (e.g., 2026-01-15)
4. Select **Status** (Pending or Done)
5. Click **➕ Add Task** button

### Updating a Task
1. **Double-click** on any task in the list to load it into the form
2. Modify the fields as needed
3. Click **✏️ Update Task** button

### Deleting a Task
1. Select a task from the list
2. Click **🗑️ Delete Task** button
3. Confirm deletion in the popup dialog

### Searching Tasks
1. Enter search term in the search box
2. Click **🔍 Search** button
3. Click **📋 Show All** to display all tasks again

### Clearing Form Fields
- Click **🔄 Clear Fields** button to reset all input fields

## 🎯 Key Features Explained

### Overdue Task Highlighting
- Tasks with deadlines before today and status "Pending" are highlighted in **red**
- Makes it easy to identify tasks that need immediate attention

### Deadline Alert Popup
- On application startup, a popup shows all overdue pending tasks
- Helps you stay on top of missed deadlines

### Automatic Sorting
- Tasks are automatically sorted by deadline (earliest first)
- Helps prioritize upcoming tasks

### Data Persistence
- All tasks are stored in `todo_list.db` SQLite database
- Data persists between application sessions
- Database is created automatically on first run

## 🛠️ Technical Details

### Database Schema
```sql
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    deadline DATE NOT NULL,
    status TEXT DEFAULT 'Pending'
)
```

### Application Architecture
- **main.py** - Entry point, initializes the application
- **database.py** - Database class with CRUD operations
- **ui.py** - TodoApp class with all GUI components and event handlers

### CRUD Operations
- **Create**: `add_task()` - Insert new task
- **Read**: `get_all_tasks()` - Fetch all tasks
- **Update**: `update_task()` - Modify existing task
- **Delete**: `delete_task()` - Remove task

## 🎨 UI Components

- **Input Fields**: Title, Description (multi-line), Deadline, Status dropdown
- **Action Buttons**: Add, Update, Delete, Clear Fields
- **Search Bar**: Search by title with Show All option
- **Task Table**: Scrollable Treeview with columns: ID, Title, Description, Deadline, Status
- **Color Coding**: Red background for overdue tasks

## ⚙️ Error Handling

The application includes validation for:
- Empty task titles
- Invalid or missing deadlines
- Incorrect date format (must be YYYY-MM-DD)
- Database connection errors
- Proper user confirmations before deletion

## 📝 Usage Tips

1. **Date Format**: Always use `YYYY-MM-DD` format (e.g., 2026-12-31)
2. **Double-Click to Edit**: Double-click any task row to load it for editing
3. **Search Reset**: Click "Show All" after searching to view all tasks
4. **Overdue Alert**: Check the startup popup for overdue tasks
5. **Visual Indicator**: Red highlighted tasks are overdue and pending

## 🔧 Customization

You can customize the application by modifying:
- **Colors**: Change color scheme in `ui.py` (`__init__` method)
- **Window Size**: Modify `root.geometry("1000x600")` in `ui.py`
- **Database Name**: Change `db_name` parameter in `Database` class
- **Column Widths**: Adjust column widths in `create_widgets()` method

## 🐛 Troubleshooting

### Issue: tkinter not found
**Solution**: Install tkinter (usually comes with Python)
```bash
# On Ubuntu/Debian
sudo apt-get install python3-tk

# On Windows/Mac - tkinter comes pre-installed with Python
```

### Issue: Database locked error
**Solution**: Close any other instances of the application

### Issue: Date validation error
**Solution**: Ensure date is in `YYYY-MM-DD` format

## 📄 License

This project is created for educational purposes. Feel free to use and modify as needed.

## 👨‍💻 Author

Created as a complete Python desktop application example using Tkinter and SQLite.

---

**Enjoy managing your tasks efficiently! 📝✨**

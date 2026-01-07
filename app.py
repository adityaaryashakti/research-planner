from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, send_file
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
from datetime import datetime, timedelta
import csv
import io
import json
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-this-in-production'
app.config['DATABASE'] = 'research_planner_web.db'

# Flask-Login setup
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# User class
class User(UserMixin):
    def __init__(self, id, username, email):
        self.id = id
        self.username = username
        self.email = email

@login_manager.user_loader
def load_user(user_id):
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    conn.close()
    if user:
        return User(user['id'], user['username'], user['email'])
    return None

# Database functions
def get_db_connection():
    conn = sqlite3.connect(app.config['DATABASE'])
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize database with tables"""
    conn = get_db_connection()
    
    # Users table
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_date DATE DEFAULT CURRENT_DATE
        )
    ''')
    
    # Tasks table
    conn.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_name TEXT NOT NULL,
            description TEXT,
            project TEXT,
            equipment TEXT,
            status TEXT,
            priority TEXT,
            deadline DATE,
            created_date DATE,
            completed_date DATE,
            notes TEXT,
            user_id INTEGER,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Projects table
    conn.execute('''
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_name TEXT NOT NULL,
            description TEXT,
            start_date DATE,
            target_date DATE,
            status TEXT,
            user_id INTEGER,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Equipment table
    conn.execute('''
        CREATE TABLE IF NOT EXISTS equipment (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            equipment_name TEXT NOT NULL,
            description TEXT,
            location TEXT,
            status TEXT,
            user_id INTEGER,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Create default admin user if not exists
    cursor = conn.execute('SELECT COUNT(*) as count FROM users')
    if cursor.fetchone()['count'] == 0:
        password_hash = generate_password_hash('admin123')
        conn.execute('''
            INSERT INTO users (username, email, password_hash)
            VALUES (?, ?, ?)
        ''', ('admin', 'admin@lab.com', password_hash))
    
    conn.commit()
    conn.close()

# Routes
@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        conn.close()
        
        if user and check_password_hash(user['password_hash'], password):
            user_obj = User(user['id'], user['username'], user['email'])
            login_user(user_obj)
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'danger')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        if password != confirm_password:
            flash('Passwords do not match!', 'danger')
            return redirect(url_for('register'))
        
        conn = get_db_connection()
        try:
            password_hash = generate_password_hash(password)
            conn.execute('''
                INSERT INTO users (username, email, password_hash)
                VALUES (?, ?, ?)
            ''', (username, email, password_hash))
            conn.commit()
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Username or email already exists!', 'danger')
        finally:
            conn.close()
    
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    conn = get_db_connection()
    today = datetime.now().date()
    seven_days_ago = today - timedelta(days=7)
    
    # Statistics
    stats = {}
    stats['total'] = conn.execute('SELECT COUNT(*) as count FROM tasks WHERE user_id = ?', 
                                  (current_user.id,)).fetchone()['count']
    stats['in_progress'] = conn.execute('SELECT COUNT(*) as count FROM tasks WHERE user_id = ? AND status = "In Progress"', 
                                        (current_user.id,)).fetchone()['count']
    stats['completed'] = conn.execute('SELECT COUNT(*) as count FROM tasks WHERE user_id = ? AND status = "Completed"', 
                                      (current_user.id,)).fetchone()['count']
    stats['overdue'] = conn.execute('SELECT COUNT(*) as count FROM tasks WHERE user_id = ? AND deadline < ? AND status != "Completed"', 
                                    (current_user.id, today)).fetchone()['count']
    stats['due_today'] = conn.execute('SELECT COUNT(*) as count FROM tasks WHERE user_id = ? AND deadline = ? AND status != "Completed"', 
                                      (current_user.id, today)).fetchone()['count']
    stats['high_priority'] = conn.execute('SELECT COUNT(*) as count FROM tasks WHERE user_id = ? AND priority = "High" AND status != "Completed"', 
                                         (current_user.id,)).fetchone()['count']
    
    # Recent tasks
    recent_tasks = conn.execute('''
        SELECT * FROM tasks 
        WHERE user_id = ? AND created_date >= ?
        ORDER BY created_date DESC
        LIMIT 10
    ''', (current_user.id, seven_days_ago)).fetchall()
    
    conn.close()
    
    return render_template('dashboard.html', stats=stats, recent_tasks=recent_tasks, today=today)

@app.route('/tasks')
@login_required
def tasks():
    conn = get_db_connection()
    
    # Get filter parameters
    status_filter = request.args.get('status', 'All')
    priority_filter = request.args.get('priority', 'All')
    search_query = request.args.get('search', '')
    
    # Build query
    query = 'SELECT * FROM tasks WHERE user_id = ?'
    params = [current_user.id]
    
    if status_filter != 'All':
        query += ' AND status = ?'
        params.append(status_filter)
    
    if priority_filter != 'All':
        query += ' AND priority = ?'
        params.append(priority_filter)
    
    if search_query:
        query += ' AND (task_name LIKE ? OR description LIKE ? OR notes LIKE ?)'
        search_param = f'%{search_query}%'
        params.extend([search_param, search_param, search_param])
    
    query += ' ORDER BY deadline ASC, priority DESC'
    
    tasks_list = conn.execute(query, params).fetchall()
    
    # Get projects and equipment for dropdowns
    projects = conn.execute('SELECT DISTINCT project FROM tasks WHERE user_id = ? AND project IS NOT NULL ORDER BY project', 
                           (current_user.id,)).fetchall()
    equipment_list = conn.execute('SELECT DISTINCT equipment FROM tasks WHERE user_id = ? AND equipment IS NOT NULL ORDER BY equipment', 
                                 (current_user.id,)).fetchall()
    
    conn.close()
    
    today = datetime.now().date()
    
    return render_template('tasks.html', tasks=tasks_list, projects=projects, 
                         equipment_list=equipment_list, today=today,
                         status_filter=status_filter, priority_filter=priority_filter,
                         search_query=search_query)

@app.route('/tasks/add', methods=['GET', 'POST'])
@login_required
def add_task():
    if request.method == 'POST':
        task_name = request.form.get('task_name')
        description = request.form.get('description')
        project = request.form.get('project')
        equipment = request.form.get('equipment')
        status = request.form.get('status')
        priority = request.form.get('priority')
        deadline = request.form.get('deadline')
        notes = request.form.get('notes')
        
        conn = get_db_connection()
        conn.execute('''
            INSERT INTO tasks (task_name, description, project, equipment, status, priority, 
                             deadline, created_date, notes, user_id)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (task_name, description, project or None, equipment or None, status, priority, 
             deadline, datetime.now().date(), notes or None, current_user.id))
        conn.commit()
        conn.close()
        
        flash('Task added successfully!', 'success')
        return redirect(url_for('tasks'))
    
    conn = get_db_connection()
    projects = conn.execute('SELECT project_name FROM projects WHERE user_id = ? ORDER BY project_name', 
                           (current_user.id,)).fetchall()
    equipment_list = conn.execute('SELECT equipment_name FROM equipment WHERE user_id = ? ORDER BY equipment_name', 
                                 (current_user.id,)).fetchall()
    conn.close()
    
    return render_template('add_task.html', projects=projects, equipment_list=equipment_list)

@app.route('/tasks/edit/<int:task_id>', methods=['GET', 'POST'])
@login_required
def edit_task(task_id):
    conn = get_db_connection()
    task = conn.execute('SELECT * FROM tasks WHERE id = ? AND user_id = ?', 
                       (task_id, current_user.id)).fetchone()
    
    if not task:
        flash('Task not found!', 'danger')
        return redirect(url_for('tasks'))
    
    if request.method == 'POST':
        task_name = request.form.get('task_name')
        description = request.form.get('description')
        project = request.form.get('project')
        equipment = request.form.get('equipment')
        status = request.form.get('status')
        priority = request.form.get('priority')
        deadline = request.form.get('deadline')
        notes = request.form.get('notes')
        
        # Update completed date if status changed to Completed
        completed_date = None
        if status == 'Completed' and task['status'] != 'Completed':
            completed_date = datetime.now().date()
        
        conn.execute('''
            UPDATE tasks 
            SET task_name=?, description=?, project=?, equipment=?, status=?, priority=?, 
                deadline=?, notes=?, completed_date=?
            WHERE id=? AND user_id=?
        ''', (task_name, description, project or None, equipment or None, status, priority, 
             deadline, notes or None, completed_date, task_id, current_user.id))
        conn.commit()
        conn.close()
        
        flash('Task updated successfully!', 'success')
        return redirect(url_for('tasks'))
    
    projects = conn.execute('SELECT project_name FROM projects WHERE user_id = ? ORDER BY project_name', 
                           (current_user.id,)).fetchall()
    equipment_list = conn.execute('SELECT equipment_name FROM equipment WHERE user_id = ? ORDER BY equipment_name', 
                                 (current_user.id,)).fetchall()
    conn.close()
    
    return render_template('edit_task.html', task=task, projects=projects, equipment_list=equipment_list)

@app.route('/tasks/delete/<int:task_id>', methods=['POST'])
@login_required
def delete_task(task_id):
    conn = get_db_connection()
    conn.execute('DELETE FROM tasks WHERE id = ? AND user_id = ?', (task_id, current_user.id))
    conn.commit()
    conn.close()
    
    flash('Task deleted successfully!', 'success')
    return redirect(url_for('tasks'))

@app.route('/equipment')
@login_required
def equipment_view():
    conn = get_db_connection()
    equipment_list = conn.execute('''
        SELECT DISTINCT equipment FROM tasks 
        WHERE user_id = ? AND equipment IS NOT NULL 
        ORDER BY equipment
    ''', (current_user.id,)).fetchall()
    conn.close()
    
    return render_template('equipment_view.html', equipment_list=equipment_list)

@app.route('/equipment/<equipment_name>')
@login_required
def equipment_tasks(equipment_name):
    conn = get_db_connection()
    tasks_list = conn.execute('''
        SELECT * FROM tasks 
        WHERE user_id = ? AND equipment = ?
        ORDER BY deadline ASC
    ''', (current_user.id, equipment_name)).fetchall()
    conn.close()
    
    today = datetime.now().date()
    
    return render_template('equipment_tasks.html', equipment_name=equipment_name, 
                         tasks=tasks_list, today=today)

@app.route('/projects')
@login_required
def project_view():
    conn = get_db_connection()
    projects = conn.execute('''
        SELECT DISTINCT project FROM tasks 
        WHERE user_id = ? AND project IS NOT NULL 
        ORDER BY project
    ''', (current_user.id,)).fetchall()
    conn.close()
    
    return render_template('project_view.html', projects=projects)

@app.route('/projects/<project_name>')
@login_required
def project_tasks(project_name):
    conn = get_db_connection()
    
    # Get project info if exists in projects table
    project_info = conn.execute('''
        SELECT * FROM projects 
        WHERE user_id = ? AND project_name = ?
    ''', (current_user.id, project_name)).fetchone()
    
    # Get tasks
    tasks_list = conn.execute('''
        SELECT * FROM tasks 
        WHERE user_id = ? AND project = ?
        ORDER BY deadline ASC
    ''', (current_user.id, project_name)).fetchall()
    conn.close()
    
    today = datetime.now().date()
    
    return render_template('project_tasks.html', project_name=project_name, 
                         project_info=project_info, tasks=tasks_list, today=today)

@app.route('/calendar')
@login_required
def calendar_view():
    month = request.args.get('month', datetime.now().month)
    year = request.args.get('year', datetime.now().year)
    
    try:
        month = int(month)
        year = int(year)
    except:
        month = datetime.now().month
        year = datetime.now().year
    
    # Get first and last day of month
    start_date = datetime(year, month, 1).date()
    if month == 12:
        end_date = datetime(year + 1, 1, 1).date() - timedelta(days=1)
    else:
        end_date = datetime(year, month + 1, 1).date() - timedelta(days=1)
    
    conn = get_db_connection()
    tasks_list = conn.execute('''
        SELECT * FROM tasks 
        WHERE user_id = ? AND deadline BETWEEN ? AND ?
        ORDER BY deadline ASC, priority DESC
    ''', (current_user.id, start_date, end_date)).fetchall()
    conn.close()
    
    today = datetime.now().date()
    
    return render_template('calendar.html', tasks=tasks_list, today=today,
                         month=month, year=year, start_date=start_date)

@app.route('/manage')
@login_required
def manage():
    conn = get_db_connection()
    projects = conn.execute('SELECT * FROM projects WHERE user_id = ? ORDER BY project_name', 
                           (current_user.id,)).fetchall()
    equipment_list = conn.execute('SELECT * FROM equipment WHERE user_id = ? ORDER BY equipment_name', 
                                 (current_user.id,)).fetchall()
    conn.close()
    
    return render_template('manage.html', projects=projects, equipment_list=equipment_list)

@app.route('/projects/add', methods=['POST'])
@login_required
def add_project():
    project_name = request.form.get('project_name')
    description = request.form.get('description')
    start_date = request.form.get('start_date')
    target_date = request.form.get('target_date')
    status = request.form.get('status')
    
    conn = get_db_connection()
    try:
        conn.execute('''
            INSERT INTO projects (project_name, description, start_date, target_date, status, user_id)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (project_name, description, start_date, target_date, status, current_user.id))
        conn.commit()
        flash('Project added successfully!', 'success')
    except sqlite3.IntegrityError:
        flash('Project name already exists!', 'danger')
    finally:
        conn.close()
    
    return redirect(url_for('manage'))

@app.route('/projects/delete/<int:project_id>', methods=['POST'])
@login_required
def delete_project(project_id):
    conn = get_db_connection()
    conn.execute('DELETE FROM projects WHERE id = ? AND user_id = ?', (project_id, current_user.id))
    conn.commit()
    conn.close()
    
    flash('Project deleted successfully!', 'success')
    return redirect(url_for('manage'))

@app.route('/equipment/add', methods=['POST'])
@login_required
def add_equipment():
    equipment_name = request.form.get('equipment_name')
    description = request.form.get('description')
    location = request.form.get('location')
    status = request.form.get('status')
    
    conn = get_db_connection()
    try:
        conn.execute('''
            INSERT INTO equipment (equipment_name, description, location, status, user_id)
            VALUES (?, ?, ?, ?, ?)
        ''', (equipment_name, description, location, status, current_user.id))
        conn.commit()
        flash('Equipment added successfully!', 'success')
    except sqlite3.IntegrityError:
        flash('Equipment name already exists!', 'danger')
    finally:
        conn.close()
    
    return redirect(url_for('manage'))

@app.route('/equipment/delete/<int:equipment_id>', methods=['POST'])
@login_required
def delete_equipment(equipment_id):
    conn = get_db_connection()
    conn.execute('DELETE FROM equipment WHERE id = ? AND user_id = ?', (equipment_id, current_user.id))
    conn.commit()
    conn.close()
    
    flash('Equipment deleted successfully!', 'success')
    return redirect(url_for('manage'))

@app.route('/export/csv')
@login_required
def export_csv():
    conn = get_db_connection()
    tasks_list = conn.execute('''
        SELECT * FROM tasks WHERE user_id = ? ORDER BY id
    ''', (current_user.id,)).fetchall()
    conn.close()
    
    # Create CSV in memory
    output = io.StringIO()
    writer = csv.writer(output)
    
    # Header
    writer.writerow(['ID', 'Task Name', 'Description', 'Project', 'Equipment', 
                    'Status', 'Priority', 'Deadline', 'Created Date', 'Completed Date', 'Notes'])
    
    # Data
    for task in tasks_list:
        writer.writerow([
            task['id'], task['task_name'], task['description'], task['project'],
            task['equipment'], task['status'], task['priority'], task['deadline'],
            task['created_date'], task['completed_date'], task['notes']
        ])
    
    # Prepare response
    output.seek(0)
    return send_file(
        io.BytesIO(output.getvalue().encode('utf-8')),
        mimetype='text/csv',
        as_attachment=True,
        download_name=f'tasks_export_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
    )

if __name__ == '__main__':
    # Initialize database
    if not os.path.exists(app.config['DATABASE']):
        init_db()
        print("Database initialized!")
        print("Default login: username='admin', password='admin123'")
    
    # Run app
    print("\n" + "="*50)
    print("Research Task Planner - Web Application")
    print("="*50)
    print("\nAccess the application at:")
    print("  Local:    http://127.0.0.1:5000")
    print("  Network:  http://[your-ip]:5000")
    print("\nDefault login:")
    print("  Username: admin")
    print("  Password: admin123")
    print("\nPress Ctrl+C to stop the server")
    print("="*50 + "\n")
    
    # Run with network access
    app.run(host='0.0.0.0', port=5000, debug=True)

"""
Setup Script - Creates all template files automatically
Run this once to create the templates folder with all HTML files
"""

import os

# Create templates directory
if not os.path.exists('templates'):
    os.makedirs('templates')
    print("✅ Created templates/ folder")

# Define all templates
templates = {
    'base.html': '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}Research Task Planner{% endblock %}</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.10.0/font/bootstrap-icons.css">
    <style>
        :root { --primary-color: #2c3e50; --secondary-color: #3498db; --success-color: #27ae60; --warning-color: #f39c12; --danger-color: #e74c3c; }
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f8f9fa; }
        .navbar { background-color: var(--primary-color) !important; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
        .navbar-brand { font-weight: bold; font-size: 1.3rem; }
        .main-content { min-height: calc(100vh - 120px); padding: 20px 0; }
        .card { border: none; box-shadow: 0 2px 8px rgba(0,0,0,0.1); margin-bottom: 20px; border-radius: 8px; }
        .card-header { background-color: var(--primary-color); color: white; font-weight: bold; border-radius: 8px 8px 0 0 !important; }
        .stat-card { border-left: 4px solid; transition: transform 0.2s; }
        .stat-card:hover { transform: translateY(-5px); }
        .stat-card.primary { border-left-color: var(--primary-color); }
        .stat-card.secondary { border-left-color: var(--secondary-color); }
        .stat-card.success { border-left-color: var(--success-color); }
        .stat-card.danger { border-left-color: var(--danger-color); }
        .stat-card.warning { border-left-color: var(--warning-color); }
        .stat-value { font-size: 2.5rem; font-weight: bold; margin: 0; }
        .stat-label { color: #6c757d; font-size: 0.9rem; text-transform: uppercase; }
        .task-overdue { background-color: #ffe6e6; }
        .task-completed { opacity: 0.7; text-decoration: line-through; }
        .priority-high { color: var(--danger-color); font-weight: bold; }
        .priority-medium { color: var(--warning-color); }
        .priority-low { color: var(--secondary-color); }
        footer { background-color: var(--primary-color); color: white; padding: 20px 0; margin-top: 40px; }
    </style>
    {% block extra_css %}{% endblock %}
</head>
<body>
    {% if current_user.is_authenticated %}
    <nav class="navbar navbar-expand-lg navbar-dark">
        <div class="container">
            <a class="navbar-brand" href="{{ url_for('dashboard') }}">
                <i class="bi bi-clipboard-data"></i> Research Planner
            </a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarNav">
                <ul class="navbar-nav me-auto">
                    <li class="nav-item"><a class="nav-link" href="{{ url_for('dashboard') }}"><i class="bi bi-speedometer2"></i> Dashboard</a></li>
                    <li class="nav-item"><a class="nav-link" href="{{ url_for('tasks') }}"><i class="bi bi-list-task"></i> All Tasks</a></li>
                    <li class="nav-item"><a class="nav-link" href="{{ url_for('equipment_view') }}"><i class="bi bi-gear"></i> Equipment</a></li>
                    <li class="nav-item"><a class="nav-link" href="{{ url_for('project_view') }}"><i class="bi bi-folder"></i> Projects</a></li>
                    <li class="nav-item"><a class="nav-link" href="{{ url_for('calendar_view') }}"><i class="bi bi-calendar3"></i> Calendar</a></li>
                    <li class="nav-item"><a class="nav-link" href="{{ url_for('manage') }}"><i class="bi bi-tools"></i> Manage</a></li>
                </ul>
                <ul class="navbar-nav">
                    <li class="nav-item dropdown">
                        <a class="nav-link dropdown-toggle" href="#" id="navbarDropdown" role="button" data-bs-toggle="dropdown">
                            <i class="bi bi-person-circle"></i> {{ current_user.username }}
                        </a>
                        <ul class="dropdown-menu dropdown-menu-end">
                            <li><a class="dropdown-item" href="{{ url_for('export_csv') }}"><i class="bi bi-download"></i> Export CSV</a></li>
                            <li><hr class="dropdown-divider"></li>
                            <li><a class="dropdown-item" href="{{ url_for('logout') }}"><i class="bi bi-box-arrow-right"></i> Logout</a></li>
                        </ul>
                    </li>
                </ul>
            </div>
        </div>
    </nav>
    {% endif %}
    
    <div class="container mt-3">
        {% with messages = get_flashed_messages(with_categories=true) %}
            {% if messages %}
                {% for category, message in messages %}
                    <div class="alert alert-{{ category }} alert-dismissible fade show" role="alert">
                        {{ message }}
                        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
                    </div>
                {% endfor %}
            {% endif %}
        {% endwith %}
    </div>
    
    <div class="main-content">
        {% block content %}{% endblock %}
    </div>
    
    {% if current_user.is_authenticated %}
    <footer class="mt-5">
        <div class="container text-center">
            <p class="mb-0">&copy; 2026 Research Task Planner. Laboratory Management System.</p>
        </div>
    </footer>
    {% endif %}
    
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    {% block extra_js %}{% endblock %}
</body>
</html>''',

    'login.html': '''{% extends "base.html" %}
{% block title %}Login{% endblock %}
{% block content %}
<div class="container">
    <div class="row justify-content-center mt-5">
        <div class="col-md-5">
            <div class="card shadow-lg">
                <div class="card-body p-5">
                    <div class="text-center mb-4">
                        <i class="bi bi-clipboard-data" style="font-size: 3rem; color: var(--primary-color);"></i>
                        <h2 class="mt-3">Research Planner</h2>
                        <p class="text-muted">Laboratory Task Management</p>
                    </div>
                    <form method="POST">
                        <div class="mb-3">
                            <label class="form-label">Username</label>
                            <input type="text" class="form-control" name="username" required autofocus>
                        </div>
                        <div class="mb-3">
                            <label class="form-label">Password</label>
                            <input type="password" class="form-control" name="password" required>
                        </div>
                        <button type="submit" class="btn btn-primary w-100 mb-3">Login</button>
                    </form>
                    <div class="text-center">
                        <a href="{{ url_for('register') }}" class="btn btn-outline-secondary">Register</a>
                    </div>
                    <hr class="my-4">
                    <div class="alert alert-info mb-0">
                        <small><strong>Default:</strong> admin / admin123</small>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}''',

    'register.html': '''{% extends "base.html" %}
{% block title %}Register{% endblock %}
{% block content %}
<div class="container">
    <div class="row justify-content-center mt-5">
        <div class="col-md-5">
            <div class="card shadow-lg">
                <div class="card-body p-5">
                    <div class="text-center mb-4">
                        <h2>Create Account</h2>
                    </div>
                    <form method="POST">
                        <div class="mb-3">
                            <label class="form-label">Username</label>
                            <input type="text" class="form-control" name="username" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label">Email</label>
                            <input type="email" class="form-control" name="email" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label">Password</label>
                            <input type="password" class="form-control" name="password" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label">Confirm Password</label>
                            <input type="password" class="form-control" name="confirm_password" required>
                        </div>
                        <button type="submit" class="btn btn-primary w-100 mb-3">Register</button>
                        <div class="text-center">
                            <a href="{{ url_for('login') }}" class="btn btn-outline-secondary">Back to Login</a>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}''',

    'dashboard.html': '''{% extends "base.html" %}
{% block title %}Dashboard{% endblock %}
{% block content %}
<div class="container">
    <h1 class="mb-4"><i class="bi bi-speedometer2"></i> Dashboard</h1>
    <div class="row g-3 mb-4">
        <div class="col-md-4 col-lg-2">
            <div class="card stat-card primary">
                <div class="card-body text-center">
                    <p class="stat-value">{{ stats.total }}</p>
                    <p class="stat-label mb-0">Total Tasks</p>
                </div>
            </div>
        </div>
        <div class="col-md-4 col-lg-2">
            <div class="card stat-card secondary">
                <div class="card-body text-center">
                    <p class="stat-value">{{ stats.in_progress }}</p>
                    <p class="stat-label mb-0">In Progress</p>
                </div>
            </div>
        </div>
        <div class="col-md-4 col-lg-2">
            <div class="card stat-card success">
                <div class="card-body text-center">
                    <p class="stat-value">{{ stats.completed }}</p>
                    <p class="stat-label mb-0">Completed</p>
                </div>
            </div>
        </div>
        <div class="col-md-4 col-lg-2">
            <div class="card stat-card danger">
                <div class="card-body text-center">
                    <p class="stat-value">{{ stats.overdue }}</p>
                    <p class="stat-label mb-0">Overdue</p>
                </div>
            </div>
        </div>
        <div class="col-md-4 col-lg-2">
            <div class="card stat-card warning">
                <div class="card-body text-center">
                    <p class="stat-value">{{ stats.due_today }}</p>
                    <p class="stat-label mb-0">Due Today</p>
                </div>
            </div>
        </div>
        <div class="col-md-4 col-lg-2">
            <div class="card stat-card danger">
                <div class="card-body text-center">
                    <p class="stat-value">{{ stats.high_priority }}</p>
                    <p class="stat-label mb-0">High Priority</p>
                </div>
            </div>
        </div>
    </div>
    <div class="row mb-4">
        <div class="col-12">
            <div class="card">
                <div class="card-body">
                    <h5><i class="bi bi-lightning-fill"></i> Quick Actions</h5>
                    <a href="{{ url_for('add_task') }}" class="btn btn-primary">New Task</a>
                    <a href="{{ url_for('tasks') }}" class="btn btn-outline-primary">View All Tasks</a>
                </div>
            </div>
        </div>
    </div>
    <div class="card">
        <div class="card-header">Recent Tasks (Last 7 Days)</div>
        <div class="card-body">
            {% if recent_tasks %}
            <table class="table table-hover">
                <thead>
                    <tr><th>Task</th><th>Status</th><th>Priority</th><th>Deadline</th></tr>
                </thead>
                <tbody>
                    {% for task in recent_tasks %}
                    <tr>
                        <td>{{ task.task_name }}</td>
                        <td><span class="badge bg-primary">{{ task.status }}</span></td>
                        <td><span class="priority-{{ task.priority|lower }}">{{ task.priority }}</span></td>
                        <td>{{ task.deadline or '-' }}</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
            {% else %}
            <div class="text-center py-4">
                <p>No recent tasks</p>
                <a href="{{ url_for('add_task') }}" class="btn btn-primary">Create Your First Task</a>
            </div>
            {% endif %}
        </div>
    </div>
</div>
{% endblock %}''',

    'tasks.html': '''{% extends "base.html" %}
{% block title %}All Tasks{% endblock %}
{% block content %}
<div class="container">
    <div class="d-flex justify-content-between align-items-center mb-4">
        <h1><i class="bi bi-list-task"></i> All Tasks</h1>
        <a href="{{ url_for('add_task') }}" class="btn btn-primary">New Task</a>
    </div>
    <div class="card mb-4">
        <div class="card-body">
            <form method="GET" class="row g-3">
                <div class="col-md-4">
                    <select name="status" class="form-select" onchange="this.form.submit()">
                        <option value="All">All Status</option>
                        <option value="Not Started">Not Started</option>
                        <option value="In Progress">In Progress</option>
                        <option value="Completed">Completed</option>
                    </select>
                </div>
                <div class="col-md-4">
                    <select name="priority" class="form-select" onchange="this.form.submit()">
                        <option value="All">All Priority</option>
                        <option value="High">High</option>
                        <option value="Medium">Medium</option>
                        <option value="Low">Low</option>
                    </select>
                </div>
                <div class="col-md-4">
                    <input type="text" name="search" class="form-control" placeholder="Search..." value="{{ search_query }}">
                </div>
            </form>
        </div>
    </div>
    <div class="card">
        <div class="card-body">
            {% if tasks %}
            <table class="table table-hover">
                <thead>
                    <tr><th>Task</th><th>Project</th><th>Status</th><th>Priority</th><th>Deadline</th><th>Actions</th></tr>
                </thead>
                <tbody>
                    {% for task in tasks %}
                    <tr>
                        <td>{{ task.task_name }}</td>
                        <td>{{ task.project or '-' }}</td>
                        <td><span class="badge bg-primary">{{ task.status }}</span></td>
                        <td><span class="priority-{{ task.priority|lower }}">{{ task.priority }}</span></td>
                        <td>{{ task.deadline or '-' }}</td>
                        <td>
                            <a href="{{ url_for('edit_task', task_id=task.id) }}" class="btn btn-sm btn-outline-primary">Edit</a>
                            <form method="POST" action="{{ url_for('delete_task', task_id=task.id) }}" style="display:inline;" onsubmit="return confirm('Delete?');">
                                <button type="submit" class="btn btn-sm btn-outline-danger">Delete</button>
                            </form>
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
            {% else %}
            <div class="text-center py-5">
                <p>No tasks found</p>
                <a href="{{ url_for('add_task') }}" class="btn btn-primary">Create First Task</a>
            </div>
            {% endif %}
        </div>
    </div>
</div>
{% endblock %}''',

    'add_task.html': '''{% extends "base.html" %}
{% block title %}Add Task{% endblock %}
{% block content %}
<div class="container">
    <h1 class="mb-4">Add New Task</h1>
    <div class="row">
        <div class="col-lg-8">
            <div class="card">
                <div class="card-body">
                    <form method="POST">
                        <div class="mb-3">
                            <label class="form-label">Task Name *</label>
                            <input type="text" name="task_name" class="form-control" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label">Description</label>
                            <textarea name="description" class="form-control" rows="3"></textarea>
                        </div>
                        <div class="row">
                            <div class="col-md-6 mb-3">
                                <label class="form-label">Project</label>
                                <input type="text" name="project" class="form-control">
                            </div>
                            <div class="col-md-6 mb-3">
                                <label class="form-label">Equipment</label>
                                <input type="text" name="equipment" class="form-control">
                            </div>
                        </div>
                        <div class="row">
                            <div class="col-md-4 mb-3">
                                <label class="form-label">Status *</label>
                                <select name="status" class="form-select" required>
                                    <option value="Not Started">Not Started</option>
                                    <option value="In Progress">In Progress</option>
                                    <option value="Completed">Completed</option>
                                </select>
                            </div>
                            <div class="col-md-4 mb-3">
                                <label class="form-label">Priority *</label>
                                <select name="priority" class="form-select" required>
                                    <option value="Medium">Medium</option>
                                    <option value="High">High</option>
                                    <option value="Low">Low</option>
                                </select>
                            </div>
                            <div class="col-md-4 mb-3">
                                <label class="form-label">Deadline</label>
                                <input type="date" name="deadline" class="form-control">
                            </div>
                        </div>
                        <div class="mb-3">
                            <label class="form-label">Notes</label>
                            <textarea name="notes" class="form-control" rows="3"></textarea>
                        </div>
                        <button type="submit" class="btn btn-primary">Save Task</button>
                        <a href="{{ url_for('tasks') }}" class="btn btn-secondary">Cancel</a>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}''',

    'edit_task.html': '''{% extends "base.html" %}
{% block title %}Edit Task{% endblock %}
{% block content %}
<div class="container">
    <h1 class="mb-4">Edit Task</h1>
    <div class="row">
        <div class="col-lg-8">
            <div class="card">
                <div class="card-body">
                    <form method="POST">
                        <div class="mb-3">
                            <label class="form-label">Task Name *</label>
                            <input type="text" name="task_name" class="form-control" value="{{ task.task_name }}" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label">Description</label>
                            <textarea name="description" class="form-control" rows="3">{{ task.description }}</textarea>
                        </div>
                        <div class="row">
                            <div class="col-md-6 mb-3">
                                <label class="form-label">Project</label>
                                <input type="text" name="project" class="form-control" value="{{ task.project }}">
                            </div>
                            <div class="col-md-6 mb-3">
                                <label class="form-label">Equipment</label>
                                <input type="text" name="equipment" class="form-control" value="{{ task.equipment }}">
                            </div>
                        </div>
                        <div class="row">
                            <div class="col-md-4 mb-3">
                                <label class="form-label">Status *</label>
                                <select name="status" class="form-select" required>
                                    <option value="Not Started" {% if task.status == 'Not Started' %}selected{% endif %}>Not Started</option>
                                    <option value="In Progress" {% if task.status == 'In Progress' %}selected{% endif %}>In Progress</option>
                                    <option value="Completed" {% if task.status == 'Completed' %}selected{% endif %}>Completed</option>
                                </select>
                            </div>
                            <div class="col-md-4 mb-3">
                                <label class="form-label">Priority *</label>
                                <select name="priority" class="form-select" required>
                                    <option value="High" {% if task.priority == 'High' %}selected{% endif %}>High</option>
                                    <option value="Medium" {% if task.priority == 'Medium' %}selected{% endif %}>Medium</option>
                                    <option value="Low" {% if task.priority == 'Low' %}selected{% endif %}>Low</option>
                                </select>
                            </div>
                            <div class="col-md-4 mb-3">
                                <label class="form-label">Deadline</label>
                                <input type="date" name="deadline" class="form-control" value="{{ task.deadline }}">
                            </div>
                        </div>
                        <div class="mb-3">
                            <label class="form-label">Notes</label>
                            <textarea name="notes" class="form-control" rows="3">{{ task.notes }}</textarea>
                        </div>
                        <button type="submit" class="btn btn-primary">Update Task</button>
                        <a href="{{ url_for('tasks') }}" class="btn btn-secondary">Cancel</a>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}''',

    'equipment_view.html': '''{% extends "base.html" %}
{% block title %}Equipment View{% endblock %}
{% block content %}
<div class="container">
    <h1 class="mb-4">Equipment View</h1>
    <div class="row">
        <div class="col-lg-4 mb-4">
            <div class="card">
                <div class="card-header">Equipment List</div>
                <div class="list-group list-group-flush">
                    {% if equipment_list %}
                        {% for eq in equipment_list %}
                        <a href="{{ url_for('equipment_tasks', equipment_name=eq.equipment) }}" class="list-group-item list-group-item-action">{{ eq.equipment }}</a>
                        {% endfor %}
                    {% else %}
                        <div class="list-group-item text-muted">No equipment found</div>
                    {% endif %}
                </div>
            </div>
        </div>
        <div class="col-lg-8">
            <div class="card">
                <div class="card-body text-center py-5">
                    <p class="text-muted">Select equipment to view tasks</p>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}''',

    'equipment_tasks.html': '''{% extends "base.html" %}
{% block title %}{{ equipment_name }} Tasks{% endblock %}
{% block content %}
<div class="container">
    <h1 class="mb-4">{{ equipment_name }}</h1>
    <a href="{{ url_for('equipment_view') }}" class="btn btn-secondary mb-3">Back</a>
    <div class="card">
        <div class="card-body">
            {% if tasks %}
            <table class="table table-hover">
                <thead>
                    <tr><th>Task</th><th>Status</th><th>Priority</th><th>Deadline</th></tr>
                </thead>
                <tbody>
                    {% for task in tasks %}
                    <tr>
                        <td>{{ task.task_name }}</td>
                        <td><span class="badge bg-primary">{{ task.status }}</span></td>
                        <td>{{ task.priority }}</td>
                        <td>{{ task.deadline or '-' }}</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
            {% else %}
            <div class="text-center py-5"><p>No tasks using this equipment</p></div>
            {% endif %}
        </div>
    </div>
</div>
{% endblock %}''',

    'project_view.html': '''{% extends "base.html" %}
{% block title %}Project View{% endblock %}
{% block content %}
<div class="container">
    <h1 class="mb-4">Project View</h1>
    <div class="row">
        <div class="col-lg-4 mb-4">
            <div class="card">
                <div class="card-header">Projects</div>
                <div class="list-group list-group-flush">
                    {% if projects %}
                        {% for proj in projects %}
                        <a href="{{ url_for('project_tasks', project_name=proj.project) }}" class="list-group-item list-group-item-action">{{ proj.project }}</a>
                        {% endfor %}
                    {% else %}
                        <div class="list-group-item text-muted">No projects found</div>
                    {% endif %}
                </div>
            </div>
        </div>
        <div class="col-lg-8">
            <div class="card">
                <div class="card-body text-center py-5">
                    <p class="text-muted">Select project to view tasks</p>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}''',

    'project_tasks.html': '''{% extends "base.html" %}
{% block title %}{{ project_name }} Tasks{% endblock %}
{% block content %}
<div class="container">
    <h1 class="mb-4">{{ project_name }}</h1>
    <a href="{{ url_for('project_view') }}" class="btn btn-secondary mb-3">Back</a>
    <div class="card">
        <div class="card-body">
            {% if tasks %}
            <table class="table table-hover">
                <thead>
                    <tr><th>Task</th><th>Status</th><th>Priority</th><th>Deadline</th></tr>
                </thead>
                <tbody>
                    {% for task in tasks %}
                    <tr>
                        <td>{{ task.task_name }}</td>
                        <td><span class="badge bg-primary">{{ task.status }}</span></td>
                        <td>{{ task.priority }}</td>
                        <td>{{ task.deadline or '-' }}</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
            {% else %}
            <div class="text-center py-5"><p>No tasks in this project</p></div>
            {% endif %}
        </div>
    </div>
</div>
{% endblock %}''',

    'calendar.html': '''{% extends "base.html" %}
{% block title %}Calendar{% endblock %}
{% block content %}
<div class="container">
    <h1 class="mb-4">Calendar View</h1>
    <div class="card mb-3">
        <div class="card-body">
            <form method="GET" class="row g-3">
                <div class="col-md-4">
                    <select name="month" class="form-select">
                        {% for m in range(1, 13) %}
                        <option value="{{ m }}" {% if m == month %}selected{% endif %}>{{ ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][m-1] }}</option>
                        {% endfor %}
                    </select>
                </div>
                <div class="col-md-4">
                    <input type="number" name="year" class="form-control" value="{{ year }}">
                </div>
                <div class="col-md-4">
                    <button type="submit" class="btn btn-primary">View</button>
                </div>
            </form>
        </div>
    </div>
    <div class="card">
        <div class="card-body">
            {% if tasks %}
            <table class="table table-hover">
                <thead>
                    <tr><th>Date</th><th>Task</th><th>Status</th><th>Priority</th></tr>
                </thead>
                <tbody>
                    {% for task in tasks %}
                    <tr>
                        <td>{{ task.deadline }}</td>
                        <td>{{ task.task_name }}</td>
                        <td><span class="badge bg-primary">{{ task.status }}</span></td>
                        <td>{{ task.priority }}</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
            {% else %}
            <div class="text-center py-5"><p>No tasks this month</p></div>
            {% endif %}
        </div>
    </div>
</div>
{% endblock %}''',

    'manage.html': '''{% extends "base.html" %}
{% block title %}Manage{% endblock %}
{% block content %}
<div class="container">
    <h1 class="mb-4">Manage Projects & Equipment</h1>
    <ul class="nav nav-tabs mb-3">
        <li class="nav-item"><a class="nav-link active" data-bs-toggle="tab" href="#projects">Projects</a></li>
        <li class="nav-item"><a class="nav-link" data-bs-toggle="tab" href="#equipment">Equipment</a></li>
    </ul>
    <div class="tab-content">
        <div class="tab-pane fade show active" id="projects">
            <button class="btn btn-primary mb-3" data-bs-toggle="modal" data-bs-target="#addProjectModal">Add Project</button>
            <div class="card">
                <div class="card-body">
                    {% if projects %}
                    <table class="table"><thead><tr><th>Project</th><th>Description</th><th>Status</th></tr></thead><tbody>
                    {% for p in projects %}<tr><td>{{ p.project_name }}</td><td>{{ p.description }}</td><td>{{ p.status }}</td></tr>{% endfor %}
                    </tbody></table>
                    {% else %}
                    <p class="text-center py-5">No projects</p>
                    {% endif %}
                </div>
            </div>
        </div>
        <div class="tab-pane fade" id="equipment">
            <button class="btn btn-primary mb-3" data-bs-toggle="modal" data-bs-target="#addEquipmentModal">Add Equipment</button>
            <div class="card">
                <div class="card-body">
                    {% if equipment_list %}
                    <table class="table"><thead><tr><th>Equipment</th><th>Location</th><th>Status</th></tr></thead><tbody>
                    {% for e in equipment_list %}<tr><td>{{ e.equipment_name }}</td><td>{{ e.location }}</td><td>{{ e.status }}</td></tr>{% endfor %}
                    </tbody></table>
                    {% else %}
                    <p class="text-center py-5">No equipment</p>
                    {% endif %}
                </div>
            </div>
        </div>
    </div>
</div>
<div class="modal fade" id="addProjectModal">
    <div class="modal-dialog">
        <div class="modal-content">
            <form method="POST" action="{{ url_for('add_project') }}">
                <div class="modal-header"><h5>Add Project</h5><button type="button" class="btn-close" data-bs-dismiss="modal"></button></div>
                <div class="modal-body">
                    <div class="mb-3"><label>Name</label><input type="text" name="project_name" class="form-control" required></div>
                    <div class="mb-3"><label>Description</label><textarea name="description" class="form-control"></textarea></div>
                    <div class="mb-3"><label>Status</label><select name="status" class="form-select"><option>Active</option><option>Completed</option></select></div>
                </div>
                <div class="modal-footer"><button type="submit" class="btn btn-primary">Save</button></div>
            </form>
        </div>
    </div>
</div>
<div class="modal fade" id="addEquipmentModal">
    <div class="modal-dialog">
        <div class="modal-content">
            <form method="POST" action="{{ url_for('add_equipment') }}">
                <div class="modal-header"><h5>Add Equipment</h5><button type="button" class="btn-close" data-bs-dismiss="modal"></button></div>
                <div class="modal-body">
                    <div class="mb-3"><label>Name</label><input type="text" name="equipment_name" class="form-control" required></div>
                    <div class="mb-3"><label>Location</label><input type="text" name="location" class="form-control"></div>
                    <div class="mb-3"><label>Status</label><select name="status" class="form-select"><option>Available</option><option>In Use</option></select></div>
                </div>
                <div class="modal-footer"><button type="submit" class="btn btn-primary">Save</button></div>
            </form>
        </div>
    </div>
</div>
{% endblock %}'''
}

# Create all template files
print("\n🚀 Creating template files...")
print("="*50)

for filename, content in templates.items():
    filepath = os.path.join('templates', filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"✅ Created: {filename}")

print("="*50)
print("\n✨ All templates created successfully!")
print("\n📂 Folder structure:")
print("   templates/")
for filename in templates.keys():
    print(f"   ├── {filename}")

print("\n🎉 Setup complete! You can now run:")
print("   python app.py")
print("\nThen open browser: http://127.0.0.1:5000")

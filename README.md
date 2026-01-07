# Research Task Planner - Laboratory Management System

Aplikasi manajemen task research yang comprehensive dengan multiple views untuk organizing tasks berdasarkan equipment, project, dan calendar.

## 📋 Features

### 1. **Dashboard**
- Real-time statistics (Total Tasks, In Progress, Completed, Overdue, Due Today, High Priority)
- Recent tasks display (last 7 days)
- Color-coded task status
- Quick overview of research progress

### 2. **All Tasks View**
- Comprehensive task listing dengan semua details
- **Multi-filter system:**
  - Filter by Status (Not Started, In Progress, Completed, Blocked, On Hold)
  - Filter by Priority (High, Medium, Low)
  - Search by task name, description, or notes
- Add, Edit, Delete tasks
- Double-click to edit
- Color coding:
  - 🟢 Green: Completed
  - 🔴 Red/Pink background: Overdue
  - 🔴 Red text: High Priority

### 3. **Equipment View**
- Split-pane interface
- List semua equipment di left pane
- Click equipment → lihat semua tasks yang menggunakan equipment tersebut
- Perfect untuk scheduling equipment usage
- Menghindari conflict penggunaan alat

### 4. **Project View**
- Split-pane interface
- List semua projects di left pane
- Click project → lihat project details dan semua tasks dalam project
- Track project progress
- Milestone tracking

### 5. **Calendar View**
- View tasks by month
- Deadline tracking
- Visual calendar organization
- Plan ahead untuk experiments

### 6. **Management Tab**
- **Projects Management:**
  - Add/Edit/Delete projects
  - Project description, start date, target date
  - Project status tracking
  
- **Equipment Management:**
  - Add/Edit/Delete equipment
  - Equipment description, location
  - Equipment status (Available, In Use, Maintenance, Broken)

### 7. **Data Management**
- **Export to CSV:** Backup tasks in spreadsheet format
- **Import from CSV:** Bulk import tasks
- **Database Backup:** Full database backup with timestamp
- **SQLite Database:** All data stored locally in `research_planner.db`

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- tkinter (usually included with Python)

### Step-by-Step Installation

1. **Install Python** (jika belum ada)
   - Download dari https://www.python.org/downloads/
   - Pastikan check "Add Python to PATH" saat install

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   
   Or manually:
   ```bash
   pip install tkcalendar
   ```

3. **Run the application**
   ```bash
   python research_planner.py
   ```

## 📖 Usage Guide

### Creating Your First Task

1. Go to **"📋 All Tasks"** tab
2. Click **"➕ New Task"** button
3. Fill in the form:
   - **Task Name*** (required): e.g., "Contact Angle Measurement"
   - **Description**: Details tentang task
   - **Project**: Pilih dari dropdown atau kosongkan
   - **Equipment**: Pilih equipment yang digunakan
   - **Status***: Not Started / In Progress / Completed / Blocked / On Hold
   - **Priority***: High / Medium / Low
   - **Deadline**: Select date dari calendar
   - **Notes**: Additional information
4. Click **"💾 Save"**

### Managing Projects

1. Go to **"⚙️ Manage"** tab → **"Projects"** subtab
2. Click **"➕ Add Project"**
3. Enter project details:
   - Project Name (e.g., "ABS/CA Bilayer Study")
   - Description
   - Start Date & Target Date
   - Status (Active/On Hold/Completed/Cancelled)

### Managing Equipment

1. Go to **"⚙️ Manage"** tab → **"Equipment"** subtab
2. Click **"➕ Add Equipment"**
3. Enter equipment details:
   - Equipment Name (e.g., "Contact Angle Analyzer")
   - Description (e.g., "Dataphysics OCA 15EC")
   - Location (e.g., "Lab Room 301")
   - Status (Available/In Use/Maintenance/Broken)

### Viewing Tasks by Equipment

1. Go to **"🔬 Equipment View"** tab
2. Click pada equipment name di left pane
3. Semua tasks yang menggunakan equipment tersebut akan muncul di right pane
4. Perfect untuk scheduling dan avoiding conflicts

### Viewing Tasks by Project

1. Go to **"📁 Project View"** tab
2. Click pada project name di left pane
3. Project details dan semua tasks dalam project akan muncul di right pane
4. Track progress per-project

### Using Calendar View

1. Go to **"📅 Calendar"** tab
2. Select month using date picker
3. Click **"Show Tasks"**
4. All tasks with deadlines in that month akan ditampilkan

### Filtering and Searching

Di **"📋 All Tasks"** tab:
- **Status Filter:** Dropdown untuk filter by status
- **Priority Filter:** Dropdown untuk filter by priority
- **Search:** Type untuk search in task name, description, atau notes
- Filters bisa dikombinasi untuk precise filtering

### Editing Tasks

**Method 1:**
- Di "All Tasks" tab, select task
- Click **"✏️ Edit Task"** button

**Method 2:**
- Double-click pada task di treeview

### Deleting Tasks

- Select task di "All Tasks" tab
- Click **"🗑️ Delete Task"** button
- Confirm deletion

### Exporting Data

**Export Tasks to CSV:**
1. Menu: File → Export Tasks to CSV
2. Choose location dan filename
3. Data akan di-export dengan semua columns

**Backup Database:**
1. Menu: File → Backup Database
2. Choose location untuk backup file
3. Full database akan di-copy dengan timestamp

### Importing Data

1. Prepare CSV file dengan columns:
   - ID, Task Name, Description, Project, Equipment, Status, Priority, Deadline, Created Date, Completed Date, Notes
2. Menu: File → Import Tasks from CSV
3. Select CSV file
4. Tasks akan di-import ke database

## 💡 Tips & Best Practices

### Workflow Recommendations

1. **Setup Phase:**
   - First, add all your projects di Management tab
   - Add all your equipment di Management tab
   - Ini akan populate dropdowns di task creation

2. **Daily Use:**
   - Start hari dengan check Dashboard untuk overview
   - Update task status as you work
   - Use Equipment View untuk check availability before booking time

3. **Weekly Planning:**
   - Use Calendar View untuk plan upcoming week
   - Check overdue tasks (red highlighting)
   - Prioritize high-priority tasks

4. **Project Management:**
   - Group related tasks under same project
   - Use Project View untuk track overall progress
   - Update project status regularly

### Task Organization Tips

- **Use descriptive task names:** "CA measurement of ABS membrane (Sample #3)" vs "measurement"
- **Add equipment info:** Helps dengan scheduling dan resource allocation
- **Set realistic deadlines:** Use calendar to avoid overloading
- **Update status regularly:** Keep dashboard accurate
- **Use notes field:** Document issues, observations, atau next steps
- **Priority setting:**
  - High: Urgent experiments, deadline-critical
  - Medium: Standard workflow
  - Low: Can be postponed, optional measurements

### Equipment Scheduling

- Check Equipment View sebelum mulai experiment
- Update task status to "In Progress" when using equipment
- Add notes jika ada maintenance issues
- Track equipment location untuk multi-lab setups

## 🗃️ Database Structure

### Tables

**tasks**
- id (PRIMARY KEY)
- task_name (TEXT)
- description (TEXT)
- project (TEXT)
- equipment (TEXT)
- status (TEXT)
- priority (TEXT)
- deadline (DATE)
- created_date (DATE)
- completed_date (DATE)
- notes (TEXT)

**projects**
- id (PRIMARY KEY)
- project_name (TEXT UNIQUE)
- description (TEXT)
- start_date (DATE)
- target_date (DATE)
- status (TEXT)

**equipment**
- id (PRIMARY KEY)
- equipment_name (TEXT UNIQUE)
- description (TEXT)
- location (TEXT)
- status (TEXT)

**Database File:** `research_planner.db` (SQLite)
**Location:** Same directory as research_planner.py

## 🎨 Color Coding System

### Task Status Colors

- **Green text:** Completed tasks
- **Red/Pink background:** Overdue tasks (deadline passed, not completed)
- **Red text:** High priority tasks
- **Default:** Normal tasks

### Status Options

- **Not Started:** Task belum dimulai
- **In Progress:** Currently working on it
- **Completed:** Task selesai (auto-sets completed_date)
- **Blocked:** Waiting for something (resources, data, approval)
- **On Hold:** Temporarily paused

### Priority Levels

- **High (Red):** Urgent, deadline-critical
- **Medium (Orange):** Standard workflow
- **Low (Blue):** Can be postponed

## 🔄 Data Persistence

- All data tersimpan di SQLite database (`research_planner.db`)
- Database dibuat otomatis saat first run
- Data persists between sessions
- Backup regularly untuk safety!

## 📊 Dashboard Metrics

**Real-time calculations:**
- **Total Tasks:** All tasks in database
- **In Progress:** Tasks with "In Progress" status
- **Completed:** Tasks with "Completed" status
- **Overdue:** Tasks past deadline yang belum completed
- **Due Today:** Tasks dengan deadline hari ini
- **High Priority:** High priority tasks yang belum completed

**Recent Tasks:**
- Shows tasks created in last 7 days
- Sorted by creation date (newest first)
- Limited to 20 most recent

## 🛠️ Troubleshooting

### Common Issues

**1. "Module tkcalendar not found"**
```bash
pip install tkcalendar
```

**2. "Database is locked"**
- Close any other instances of the app
- Check if database file is open in another program

**3. "Permission denied" error**
- Make sure you have write permission in directory
- Run as administrator if needed

**4. Calendar picker tidak muncul**
- Install tkcalendar: `pip install tkcalendar`
- Restart application

**5. Data hilang setelah close app**
- Data seharusnya persists di database file
- Check if `research_planner.db` file exists
- Jika file hilang, restore dari backup

## 🔐 Data Security

- **Local storage:** All data stored locally, no cloud
- **Backup:** Regular backups recommended
- **Privacy:** No data sent anywhere
- **Portable:** Copy database file untuk move data

## 📝 Future Enhancement Ideas

Potential features untuk future versions:
- [ ] Gantt chart visualization
- [ ] Export to PDF reports
- [ ] Email reminders for deadlines
- [ ] Collaborative features (multi-user)
- [ ] Attachment support (link files to tasks)
- [ ] Time tracking per task
- [ ] Resource allocation optimization
- [ ] Mobile companion app
- [ ] Integration dengan lab equipment
- [ ] Auto-backup to cloud

## 🤝 Support

Untuk questions, bug reports, atau feature requests:
- Check Troubleshooting section first
- Document error messages
- Note steps to reproduce issues

## 📄 License

This is a custom application developed for laboratory research management.

## 👨‍🔬 Perfect For:

- **Research laboratories** dengan multiple projects
- **PhD students** managing multiple experiments
- **Lab managers** coordinating equipment usage
- **Research teams** needing task visibility
- **Anyone** needing structured research workflow

---

**Version:** 1.0
**Last Updated:** January 2026
**Developed for:** Laboratory Research Management

Happy researching! 🔬📊✨

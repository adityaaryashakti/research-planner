# 🚀 QUICK START GUIDE - Research Task Planner

## Installation (5 menit)

1. **Install tkcalendar package:**
   ```bash
   pip install tkcalendar
   ```

2. **Run the application:**
   ```bash
   python research_planner.py
   ```

## First Time Setup (10 menit)

### Step 1: Add Your Projects
1. Buka tab **"⚙️ Manage"**
2. Go to **"Projects"** subtab
3. Click **"➕ Add Project"**
4. Contoh projects untuk Anda:
   - "ABS/CA Bilayer Membrane Study"
   - "PVP Electrospinning Optimization"
   - "Contact Angle Analysis"
   - "WVTR Characterization"

### Step 2: Add Your Equipment
1. Stay di tab **"⚙️ Manage"**
2. Go to **"Equipment"** subtab
3. Click **"➕ Add Equipment"**
4. Contoh equipment di lab Anda:
   - **Contact Angle Analyzer**
     - Location: Lab Room 301
     - Status: Available
   
   - **Capillary Flow Porometer**
     - Location: Lab Room 301
     - Status: Available
   
   - **DMPC Setup**
     - Location: Lab Room 302
     - Status: Available
   
   - **Electrospinning Machine**
     - Location: Lab Room 303
     - Status: Available
   
   - **SEM**
     - Location: Characterization Lab
     - Status: Available
   
   - **FTIR**
     - Location: Characterization Lab
     - Status: Available

### Step 3: Create Your First Tasks
1. Go to **"📋 All Tasks"** tab
2. Click **"➕ New Task"**
3. Contoh tasks untuk research Anda:

**Task Example 1:**
- Task Name: "Contact Angle Measurement - ABS Membrane"
- Description: "Measure advancing and receding contact angles for ABS electrospun membrane"
- Project: ABS/CA Bilayer Membrane Study
- Equipment: Contact Angle Analyzer
- Status: Not Started
- Priority: High
- Deadline: [pilih tanggal]
- Notes: "Use DI water, 5 measurements per sample"

**Task Example 2:**
- Task Name: "Electrospinning - CA Bottom Layer"
- Description: "Spin CA layer with hydrophilic properties for bilayer membrane"
- Project: ABS/CA Bilayer Membrane Study
- Equipment: Electrospinning Machine
- Status: Not Started
- Priority: High
- Deadline: [pilih tanggal]
- Notes: "CA concentration: 12 wt%, voltage: 15 kV, distance: 15 cm"

**Task Example 3:**
- Task Name: "DMPC Testing - Sample Batch 3"
- Description: "Water vapor transmission rate measurement using DMPC setup"
- Project: ABS/CA Bilayer Membrane Study
- Equipment: DMPC Setup
- Status: Not Started
- Priority: Medium
- Deadline: [pilih tanggal]
- Notes: "Temperature: 23°C, RH gradient: 0-75%"

## Daily Workflow

### Morning Check (2 menit)
1. Open app
2. Check **"📊 Dashboard"**:
   - Lihat "Due Today" count
   - Check "Overdue" tasks (jika ada)
   - Review "Recent Tasks"

### Planning Equipment Use (5 menit)
1. Go to **"🔬 Equipment View"**
2. Click equipment yang mau dipakai
3. Check tasks yang sudah scheduled
4. Avoid conflicts

### During Work
1. Update task status ke **"In Progress"** saat mulai
2. Add notes jika ada observations atau issues
3. Mark **"Completed"** when done

### End of Day (5 menit)
1. Update all task statuses
2. Add notes untuk continuity besok
3. Check calendar untuk planning tomorrow

## Useful Features

### Quick Filtering
Di "All Tasks" tab:
- **Filter by Status:** Lihat hanya "In Progress" tasks
- **Search:** Type "contact angle" untuk find related tasks
- **Priority Filter:** Show only "High" priority

### Calendar Planning
1. Go to **"📅 Calendar"** tab
2. Select bulan depan
3. Plan deadlines untuk avoid overload

### Export for Reports
1. Menu → File → Export Tasks to CSV
2. Open di Excel untuk analysis atau reporting

### Backup Your Data
1. Menu → File → Backup Database
2. Simpan backup file di safe location
3. Recommended: Weekly backups

## Tips for Your Research

### Task Naming Convention
Good examples:
- ✅ "CA Measurement - ABS Sample #3"
- ✅ "DMPC Test - Bilayer Batch 5"
- ✅ "SEM Imaging - Cross-section Analysis"

Avoid:
- ❌ "measurement"
- ❌ "test"
- ❌ "experiment"

### Priority Setting for Your Work
**High Priority:**
- Measurements dengan deadline publikasi
- Experiments that block other tasks
- Equipment dengan limited booking slots
- Reviewer responses

**Medium Priority:**
- Standard characterization
- Regular measurements
- Data analysis tasks

**Low Priority:**
- Exploratory measurements
- Optional characterizations
- Literature review tasks

### Project Organization
Organize tasks by research stage:
1. **Sample Preparation**
   - Electrospinning
   - Heat treatment
   - Sample cutting

2. **Characterization**
   - Contact angle
   - Porometry
   - SEM/FTIR

3. **Performance Testing**
   - DMPC/WVTR
   - Wicking tests
   - Durability tests

4. **Data Analysis**
   - Python analysis
   - Statistical analysis
   - Figure preparation

5. **Writing**
   - Draft writing
   - Revision
   - Submission

## Keyboard Shortcuts

- **Double-click** on task → Edit task
- **Search box** → Real-time filtering
- **Tab key** → Navigate between fields

## Common Scenarios

### Scenario 1: Equipment Conflict
Problem: Need to use Contact Angle Analyzer but don't know if available
Solution:
1. Go to Equipment View
2. Click "Contact Angle Analyzer"
3. Check scheduled tasks
4. Find free slot

### Scenario 2: Missed Deadline
Problem: Task is overdue (red background)
Solution:
1. Edit task
2. Update deadline or status
3. Add notes why delayed
4. Plan completion

### Scenario 3: Project Progress Check
Problem: Need to know project status for meeting
Solution:
1. Go to Project View
2. Click project name
3. See all tasks and status
4. Calculate completion %

### Scenario 4: Planning Next Week
Problem: Need to organize next week's experiments
Solution:
1. Go to Calendar tab
2. View next week
3. Add new tasks with deadlines
4. Balance workload

## Data Safety

**Important Files:**
- `research_planner.db` - YOUR DATA!
- Keep this file safe
- Backup regularly
- Don't delete accidentally

**Backup Strategy:**
1. Weekly: Manual backup via menu
2. Before major changes: Quick backup
3. Monthly: Copy database file to cloud/external drive

## Getting Help

If something doesn't work:
1. Check README.md for detailed docs
2. Check Troubleshooting section
3. Verify tkcalendar is installed
4. Restart application

## Next Steps

After comfortable with basics:
1. Explore filtering combinations
2. Try CSV export for data analysis
3. Use notes field extensively
4. Develop your own workflow

---

**Remember:**
- Update tasks regularly untuk accurate dashboard
- Use descriptive names dan notes
- Backup your data weekly
- Check equipment availability before planning

**You're all set! Start planning your research! 🔬✨**

# AFDP M&E MIS - User Guide

## Table of Contents
1. [Getting Started](#getting-started)
2. [User Roles & Permissions](#user-roles--permissions)
3. [Dashboard Overview](#dashboard-overview)
4. [Managing Workplans](#managing-workplans)
5. [Indicator Management](#indicator-management)
6. [Data Entry](#data-entry)
7. [Review & Approval](#review--approval)
8. [Generating Reports](#generating-reports)
9. [Data Import/Export](#data-importexport)
10. [Tips & Best Practices](#tips--best-practices)

---

## Getting Started

### Logging In

1. Open your web browser
2. Navigate to: `http://your-domain.com` or `http://server-ip:8000`
3. Enter your username and password
4. Click "Login"

![Login Screen](images/login.png)

### First Time Login

On your first login, you should:
1. Review your profile information
2. Change your default password
3. Familiarize yourself with the dashboard
4. Review your assigned indicators (if applicable)

---

## User Roles & Permissions

### Viewer
**Can:**
- View all data and reports
- Access dashboard
- Download reports

**Cannot:**
- Add or edit data
- Approve submissions
- Manage users

**Use Cases:**
- Senior management
- External stakeholders
- Auditors

### Data Entry
**Can:**
- View data
- Add new data entries
- Edit own draft submissions
- Upload supporting documents

**Cannot:**
- Edit submitted data
- Approve data
- Delete data

**Use Cases:**
- Field officers
- Program staff
- Data collectors

### Data Editor
**Can:**
- All Data Entry permissions
- Edit own submitted data (before approval)
- Modify data collection forms

**Cannot:**
- Approve data
- Edit approved data

**Use Cases:**
- Team leads
- Coordinators

### Reviewer (Level 1, 2, 3)
**Can:**
- All Data Entry/Editor permissions
- Review data submissions
- Approve or reject submissions at their level
- Add review comments

**Cannot:**
- Approve beyond their review level
- Delete approved data

**Use Cases:**
- M&E Officers
- Department heads
- Technical specialists

### Administrator
**Can:**
- All system functions except superuser tasks
- Manage indicators and activities
- Configure workflows
- Generate all reports

**Cannot:**
- Modify system settings
- Manage superusers

**Use Cases:**
- M&E Manager
- Program Manager

### Super Administrator
**Can:**
- Complete system control
- User management
- System configuration
- Database management

**Use Cases:**
- IT Administrator
- System Owner

---

## Dashboard Overview

### Main Dashboard Components

#### 1. Statistics Cards
- **Total Indicators**: Number of active indicators
- **Approved Data**: Successfully approved submissions
- **Pending Review**: Data awaiting approval
- **Ongoing Activities**: Current activities in progress

#### 2. Charts & Visualizations
- **Activities Status**: Pie chart showing activity distribution
- **Data Submission Status**: Bar chart of submission progress

#### 3. Recent Submissions Table
(For Reviewers and Administrators)
- Shows latest data submissions
- Quick access to review
- Status indicators

#### 4. My Indicators Table
(For Data Entry Users)
- Lists assigned indicators
- Quick "Add Data" buttons
- Target information

### Navigation Menu

**Left Sidebar Menu:**
- Dashboard
- Fiscal Years
- Results Framework
- Indicators
- Activities
- Data Entry
- Reports
- User Management (Admin only)
- Audit Logs (Admin only)

---

## Managing Workplans

### Creating a Fiscal Year

1. Navigate to: **Fiscal Years** in sidebar
2. Click "Add Fiscal Year"
3. Fill in:
   - Name (e.g., "FY 2024/2025")
   - Start Date
   - End Date
   - Is Current (check for active year)
4. Click "Save"

### Setting Up Results Framework

#### Step 1: Create Impact Statement
1. Go to **Results Framework**
2. Click "Add Result Framework"
3. Select:
   - Fiscal Year
   - Level: Impact
   - Code: IMP-001
   - Description: Your impact statement
4. Save

#### Step 2: Add Outcomes
1. Create new Result Framework
2. Select:
   - Same Fiscal Year
   - Level: Outcome
   - Code: OUT-1
   - Parent: Select your Impact
   - Description: Outcome statement
3. Save
4. Repeat for additional outcomes

#### Step 3: Add Outputs
1. Create new Result Framework
2. Select:
   - Same Fiscal Year
   - Level: Output
   - Code: OP-1.1
   - Parent: Select relevant Outcome
   - Description: Output statement
3. Save

### Creating Activities

1. Navigate to **Activities**
2. Click "Add Activity"
3. Fill in:
   - Result Framework: Select output
   - Code: ACT-1.1.1
   - Name: Activity name
   - Description: Detailed description
   - Start Date / End Date
   - Budget Allocated
   - Responsible Person
   - Status: Planned/Ongoing/Completed
4. Save

---

## Indicator Management

### Creating an Indicator

1. Go to **Indicators**
2. Click "Add Indicator"
3. Fill in Basic Information:
   - **Result Framework**: Link to output
   - **Code**: IND-1.1.1
   - **Name**: Clear indicator name
   - **Definition**: Precise definition

4. Select Data Type:
   - Quantitative: Numeric data
   - Qualitative: Narrative data
   - Both: Both types required

5. Set Targets:
   - **Baseline Value**: Starting value
   - **Baseline Year**: Reference year
   - **Annual Target**: Year-end target
   - **Unit of Measure**: e.g., "Number", "Percentage"

6. Configure Reporting:
   - **Reporting Frequency**: Monthly/Quarterly/Semi-Annual/Annual
   - **Data Source**: Where data comes from
   - **Responsible Person**: Who submits data

7. Click "Save"

### Viewing Indicator Progress

1. Open any indicator
2. Scroll to "Data Entries" section
3. View:
   - All submissions
   - Approved values
   - Progress towards target
   - Progress percentage (calculated automatically)

---

## Data Entry

### Entering Indicator Data

#### Method 1: Via Dashboard
1. From Dashboard, find "My Indicators" section
2. Click "Add Data" button next to indicator
3. Form opens with indicator pre-selected

#### Method 2: Via Data Entry Menu
1. Click "Data Entry" in sidebar
2. Click "Add Indicator Data"
3. Select indicator from dropdown

#### Form Fields:

**Required Fields:**
- **Indicator**: Select from dropdown
- **Reporting Period**: Monthly/Quarterly/etc.
- **Period Start Date**: Beginning of reporting period
- **Period End Date**: End of reporting period

**Data Fields:**
- **Value**: Numeric value (for quantitative)
- **Narrative**: Text description (for qualitative)
- **Disaggregated Data**: Click "Add" to enter JSON format:
  ```json
  {
    "male": 245,
    "female": 305,
    "youth": 180
  }
  ```

**Optional:**
- **Supporting Documents**: Upload evidence files
- **Status**: Draft (save without submitting) or Submitted

### Saving Options

**Save as Draft:**
- Data saved but not sent for review
- Can edit anytime
- Not visible to reviewers

**Submit for Review:**
- Data sent to review workflow
- Cannot edit once submitted
- Reviewers notified

### Editing Data

**Before Submission:**
1. Go to Data Entry list
2. Find your entry
3. Click pencil icon to edit
4. Make changes
5. Save or Submit

**After Submission:**
- Cannot edit unless rejected
- If rejected, status returns to "Draft"
- Make corrections based on reviewer comments
- Resubmit

---

## Review & Approval

### Review Workflow

**Levels:**
1. Submitted → Review Level 1
2. Review Level 1 → Review Level 2
3. Review Level 2 → Review Level 3
4. Review Level 3 → Approved

### Reviewing Data

1. Navigate to **Data Entry**
2. Filter by Status: "Submitted" or "Review Level X"
3. Click on submission to review
4. Check:
   - Data accuracy
   - Supporting documents
   - Narrative quality
   - Alignment with indicator definition

5. Actions:
   **To Approve:**
   - Select Status: Next review level or "Approved"
   - Add approval comments (optional)
   - Click "Save"
   
   **To Reject:**
   - Select Status: "Rejected"
   - Add detailed rejection comments (required)
   - Explain what needs correction
   - Click "Save"

### Review Comments

**Good Comments:**
✓ "Data verified against training registers. Approved."
✓ "Please add supporting documentation from district office."
✓ "Narrative needs more detail on implementation challenges."

**Poor Comments:**
✗ "OK"
✗ "Rejected"
✗ No comment

---

## Generating Reports

### Quick Reports

1. Navigate to **Reports**
2. Click "Generate Report"
3. Select:
   - Report Type
   - Fiscal Year
   - Period (Start/End dates)
   - Indicators (if applicable)
4. Click "Generate"
5. Download in preferred format

### Report Types

#### 1. Monthly Progress Report
- All indicator data for the month
- Activities completed
- Budget utilization
- Challenges and lessons learned

#### 2. Quarterly Report
- Cumulative progress
- Trend analysis
- Comparative charts
- Recommendations

#### 3. Annual Report
- Full year overview
- Target vs Achievement
- Success stories
- Future outlook

#### 4. Indicator Performance Report
- Focus on specific indicators
- Detailed progress tracking
- Disaggregated data analysis
- Charts and tables

#### 5. Results Framework Report
- Complete logframe
- All levels (Impact → Output)
- Progress at each level
- Alignment check

### Custom Reports

1. Go to **Report Templates**
2. Click "Add Template"
3. Define:
   - Template Name
   - Report Type: Custom
   - Template Structure (JSON)
4. Configure:
   - Data sources
   - Chart types
   - Table formats
5. Save and use for generation

---

## Data Import/Export

### Importing Data

#### Step 1: Download Template
1. Navigate to model (e.g., Indicators)
2. Click "Import" button
3. Click "Download template"
4. Save Excel file

#### Step 2: Fill Template
- Open template in Excel
- Fill data according to column headers
- **Important**: 
  - Keep column names unchanged
  - Use correct date format (YYYY-MM-DD)
  - Match indicator codes exactly
  - No empty rows in middle

Example:
```
indicator_code | reporting_period | period_start_date | period_end_date | value | narrative
IND-1.1.1     | quarterly       | 2024-07-01       | 2024-09-30     | 450   | Training completed
IND-1.1.2     | quarterly       | 2024-07-01       | 2024-09-30     | 35    | Good adoption rate
```

#### Step 3: Upload and Import
1. Click "Import" button
2. Choose your filled file
3. Click "Submit"
4. Review import results:
   - Success count
   - Error count
   - Error details
5. Fix any errors and re-import if needed

### Exporting Data

1. Select items to export (or leave blank for all)
2. From "Action" dropdown, select "Export"
3. Choose format:
   - Excel (.xlsx) - Recommended
   - CSV (.csv) - For other systems
   - JSON (.json) - For technical use
4. Click "Go"
5. File downloads automatically

### Bulk Operations

**Import Multiple Records:**
- Use Excel template
- Can import hundreds of records at once
- Faster than manual entry

**Update Existing Records:**
- Export current data
- Modify in Excel
- Re-import with updates

---

## Tips & Best Practices

### Data Entry

✓ **DO:**
- Enter data promptly after activities
- Include detailed narratives
- Attach supporting documents
- Double-check figures before submitting
- Use consistent terminology

✗ **DON'T:**
- Wait until deadline to enter all data
- Submit incomplete information
- Ignore validation errors
- Enter estimated data without noting it

### Review Process

✓ **DO:**
- Review submissions within 2 business days
- Provide constructive feedback
- Verify data against source documents
- Ask for clarification if needed
- Document approval rationale

✗ **DON'T:**
- Approve without verification
- Give vague rejection reasons
- Delay reviews unnecessarily
- Approve incorrect data

### Report Generation

✓ **DO:**
- Generate reports regularly
- Share with stakeholders
- Archive important reports
- Use charts to illustrate trends
- Include recommendations

✗ **DON'T:**
- Generate reports without reviewing data quality
- Wait for year-end to check progress
- Ignore data gaps
- Over-complicate visualizations

### System Usage

✓ **DO:**
- Keep your password secure
- Log out when finished
- Update profile information
- Report technical issues promptly
- Attend training sessions

✗ **DON'T:**
- Share login credentials
- Leave computer unlocked
- Ignore system notifications
- Bypass approval workflows

---

## Frequently Asked Questions

**Q: I forgot my password. What should I do?**
A: Contact your system administrator to reset your password.

**Q: Can I delete approved data?**
A: No, only administrators can delete approved data. Contact admin if correction needed.

**Q: How do I see my submission history?**
A: Go to Data Entry, filter by "Submitted by: Me"

**Q: Can I work offline?**
A: No, the system requires internet connection. Plan data entry when connected.

**Q: What file formats can I upload?**
A: PDF, Word, Excel, images (JPG, PNG), up to 10MB per file

**Q: Why was my data rejected?**
A: Check the review comments for specific reasons. Correct issues and resubmit.

**Q: Can I export my reports to PowerPoint?**
A: Generate as PDF or Excel, then copy charts/tables to PowerPoint.

**Q: How long is data retained?**
A: All data is retained indefinitely per organizational policy.

---

## Getting Help

### Technical Support
- **Email**: support@afdp.org
- **Phone**: +255-XXX-XXXXXX
- **Hours**: Monday-Friday, 8:00 AM - 5:00 PM

### Training
- New user orientation: First Monday of each month
- Advanced features training: Quarterly
- Video tutorials: Available in system help section

### Documentation
- User Guide: This document
- Technical Documentation: For administrators
- Quick Reference Cards: Available for download

---
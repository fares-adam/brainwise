# Scrum Management App

A comprehensive Frappe/ERPNext application for managing scrum processes, performance reviews, and team assignments in an agile development environment.

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Frappe](https://img.shields.io/badge/Frappe-15.0+-green.svg)](https://frappeframework.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/Tests-Passing-brightgreen.svg)]()

## Table of Contents

- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)

- [Usage](#usage)
- [Development](#development)
- [Contributing](#contributing)
- [Troubleshooting](#troubleshooting)
- [License](#license)

## Features

### Core Functionality
- **Performance Review Management**: Complete workflow for employee performance reviews.
- **Team Assignment Tracking**: Manage employee roles and project assignments.
- **Role-based Access Control**: Secure permissions based on user roles.
- **Workflow Automation**: Automated status transitions and approval processes.
- **RESTful API**: Integration-ready API endpoints for external systems.

### Performance Review Workflow
```
Pending Review → Review Scheduled → Feedback Provided → Under Approval → Review Approved/Rejected
```

**Key Features:**
- Automated status transitions with validation.
- Manager feedback and approval system.
- Historical review tracking and analytics.
- Custom review scheduling with time slots.
- Manager notes and rejection reasons.

### User Roles & Permissions

| Role               | Permissions     | Description                              |
|--------------------|-----------------|------------------------------------------|
| Administrator      | Full Access     | Complete control over all features       |
| Tech Lead          | Full Access     | Complete control over all features       |
| Scrum Manager      | Read Access     | View performance data and reports        |
| Software Developer | Self Access     | View own reviews and assignments         |
| Guest              | No Access       | Secure by default                        |

### Technical Features
- **Custom Fields**: Automatic creation of role-based fields.
- **Validation**: Comprehensive data validation and integrity checks.
- **Audit Trail**: Complete activity logging and tracking.
- **Responsive UI**: Mobile-friendly interface.
- **Multi-language Support**: Internationalization ready.

## Prerequisites

- **Frappe Framework**: v15.0+
- **ERPNext**: v15.0+
- **Python**: 3.10+
- **Node.js**: 16+
- **MariaDB/MySQL**: 10.3+
- **Redis**: 6.0+

## Installation

### Manual Installation

```bash
# Clone the repository
git clone https://github.com/your-username/scrum_management.git apps/scrum_management

# Install Python dependencies
cd apps/scrum_management
pip install -e .

# Install Node.js dependencies
npm install

# Install on your site
bench --site your-site.com install-app erpnext
bench --site your-site.com install-app hrms
bench --site your-site.com install-app scrum_management

# Build assets
bench build --app scrum_management
```



## Usage

### Performance Reviews

#### Creating a Performance Review

1. **Navigate**: Scrum Management → Performance Review → New
2. **Select Employee**: Choose the employee for review
3. **Set Status**: Initial status (usually "Pending Review")
4. **Save**: Create the review record

#### Managing Review Workflow

1. **Schedule Review**:
   - Click "Schedule" button
   - Set review date and time
   - Status changes to "Review Scheduled"

2. **Add Feedback**:
   - Click "Add Feedback" button
   - Enter detailed feedback
   - Status changes to "Feedback Provided"

3. **Submit for Approval**:
   - Click "Submit to Management"
   - Status changes to "Under Approval"

4. **Approve/Reject**:
   - Management can approve or reject
   - Add manager notes if rejecting
   - Status changes to "Review Approved/Rejected"

#### Status Transitions

| Current Status     | Allowed Transitions               | Required Actions                 |
|--------------------|-----------------------------------|----------------------------------|
| Pending Review     | Review Scheduled                 | Schedule review                 |
| Review Scheduled   | Feedback Provided, Pending Review | Add feedback or reschedule      |
| Feedback Provided  | Under Approval, Review Scheduled | Submit for approval or edit feedback |
| Under Approval     | Review Approved, Review Rejected | Approve or reject with notes    |
| Review Rejected    | Feedback Provided                | Edit feedback and resubmit      |
| Review Approved    | None                             | Final state                     |

#### Assigning Employees

1. **Navigate**: Scrum Management → Assigned Employee → New
2. **Select Project**: Choose the employee in multiselect table
3. **Save**: Save the project

## Development

### Project Structure

```
scrum_management/
├── scrum_management/
│   ├── api/                    # API endpoints
│   │   ├── auth.py            # Authentication API
│   │   ├── employee.py        # Employee API
│   │   └── project.py         # Project API
│   ├── scrum_management/
│   │   └── doctype/           # Document types
│   │       ├── performance_review/
│   │       │   ├── performance_review.json
│   │       │   ├── performance_review.py
│   │       │   ├── performance_review.js
│   │       │   └── test_performance_review.py
│   │       └── assigned_employee/
│   │           ├── assigned_employee.json
│   │           ├── assigned_employee.py
│   │           └── test_assigned_employee.py
│   ├── tests/                 # Test modules
│   │   ├── test_permissions.py
│   │   └── run_tests.py
│   ├── fixtures/              # Data fixtures
│   │   └── custom_field.json
│   └── hooks.py              # App hooks
├── docs/                     # Documentation
├── tests/                    # Additional tests
├── pyproject.toml           # Project configuration
└── README.md                 # This file
```

### Development Setup

```bash
# Clone the repository
git clone https://github.com/your-username/scrum_management.git
cd scrum_management

# Install development dependencies
pip install -e .[dev]

# Install pre-commit hooks
pre-commit install

# Set up development environment
bench --site your-site.com install-app scrum_management
bench build --app scrum_management

# Start bench
bench start

# Migrate
bench migrate
```

### Debugging

#### Enable Debug Mode

```bash
bench --site your-site.com set-config -g debug 1
```

### Assumptions

The following assumptions were made regarding user hierarchy and permissions:

1. **Role Hierarchy** (from lowest to highest):
   - Software Developer
   - Scrum Manager
   - Tech Lead
   - Administrator

2. **Visibility & Access**:
   - **Software Developers**:
     - Can only see projects they are assigned to
     - Can only see data within their company and department
   - **Scrum Managers**:
     - Can see projects within their department
     - Can see employees belonging to their department
   - **Tech Leads**:
     - Full access to department-level and project-level data
   - **Administrators**:
     - Full system-wide access

3. **Data Restrictions**:
   - Employees cannot access other employees’ performance reviews unless they have a higher role
   - Role-based access applies across all modules (Performance Review, Assigned Employee, Projects)
   - Default permissions are assumed to be enforced via `custom_role_type` field for Employee doctype

## Performance Review Flow

The Performance Review workflow uses **buttons** for all actions, ensuring a smooth and controlled process:

### 1. Review Creation
- **Who**: Scrum Manager or Tech Lead
- **Action**: Flag a Software Developer for review by creating a **Performance Review** document
- **Initial Status**: `Pending Review`

### 2. Scheduling the Review
- **Who**: Scrum Manager or Tech Lead
- **Action**: Click the **Schedule** button to select a date and time
- **Status Transition**: `Pending Review` → `Review Scheduled`

### 3. Providing Feedback
- **Who**: Scrum Manager
- **Action**: Click the **Add Feedback** button, enter feedback, and save
- **Status Transition**: `Review Scheduled` → `Feedback Provided`
- **Optional**: Scrum Manager can **edit feedback** using the same button

### 4. Submitting for Approval
- **Who**: Scrum Manager
- **Action**: Click the **Submit to Management** button
- **Status Transition**: `Feedback Provided` → `Under Approval`

### 5. Approval or Rejection
- **Who**: Tech Lead
- **Action**: Use the **Approve** or **Reject** buttons
- **Status Transition**:
  - Approve → `Review Approved`
  - Reject → `Review Rejected`

### 6. Review Cycle Continuation
- If a review is rejected, the Scrum Manager can:
  - Edit feedback via **Add Feedback** button
  - Resubmit using **Submit to Management** button
- **Cycle**: `Review Rejected` → `Feedback Provided` → `Under Approval` → `Review Approved/Rejected`

### Status Transitions Overview

| Current Status      | Button Actions                                | Next Status             |
|--------------------|-----------------------------------------------|------------------------|
| Pending Review      | Schedule                                      | Review Scheduled       |
| Review Scheduled    | Add Feedback / Reschedule                     | Feedback Provided      |
| Feedback Provided   | Edit Feedback / Submit to Management          | Under Approval         |
| Under Approval      | Approve / Reject                              | Review Approved/Rejected |
| Review Rejected     | Edit Feedback / Submit to Management          | Feedback Provided      |
| Review Approved     | None (final state)                            | -                      |

## Contributing

We welcome contributions! Please follow these guidelines:

### Development Workflow

1. **Fork** the repository
2. **Create** a feature branch: `git checkout -b feature/amazing-feature`
3. **Make** your changes
4. **Add** tests for new functionality
5. **Run** tests: `bench --site your-site.com run-tests scrum_management`
6. **Commit** your changes: `git commit -m 'Add amazing feature'`
7. **Push** to the branch: `git push origin feature/amazing-feature`
8. **Open** a Pull Request

### Code Standards

- Follow PEP 8 for Python code
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Write comprehensive tests
- Update documentation for new features

### Pre-commit Hooks

The project uses pre-commit hooks to ensure code quality:

```bash
# Install pre-commit
pip install pre-commit

# Install hooks
pre-commit install

# Run manually
pre-commit run --all-files
```
# Project Checklist

- [x] All models created
- [x] Performance Review Workflow
- [x] Security & Permissions
- [x] API Implementation
- [ ] Logging
- [ ] Testing

---

## Notes on API Implementation

For our project, we had the option to use Frappe's built-in REST API endpoints.  
However, we chose to implement whitelisted custom API endpoints instead.  
and even used erpnext
**Reasons for choosing custom whitelisted APIs:**

- **Fine-grained control:** Only specific functions are exposed to the client, reducing unintended access.
- **Enhanced security:** Limits API exposure and helps enforce permission checks more strictly.
- **Custom behavior:** Allows us to tailor input/output formats and logic to the exact needs of our application.
- **Future flexibility:** Makes it easier to add new endpoints or modify existing ones without affecting the default Frappe API.

This approach strikes a balance between leveraging Frappe’s framework and maintaining control over our backend logic.
### Getting Help

1. **Check Documentation**: Review this README and inline code comments
2. **Search Issues**: Look for similar issues in the GitHub repository
3. **Create Issue**: Open a new issue with detailed information
4. **Community Support**: Ask questions in Frappe community forums

### Debug Information

When reporting issues, please include:

- Frappe version: `bench version`
- App version: Check `pyproject.toml`
- Error logs: `tail -f logs/frappe.log`
- System information: OS, Python version, etc.
- Steps to reproduce the issue

## Troubleshooting

No specific troubleshooting steps were provided in the original README. Refer to the **Debugging** section for enabling debug mode and the **Getting Help** section for reporting issues.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- **Frappe Framework** team for the excellent framework
- **ERPNext** community for inspiration and support
- **Contributors** who have helped improve this app

## Support

- **Email**: fares.adam.12@gmail.com
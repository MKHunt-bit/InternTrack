
# InternTrack

A full-stack web application designed to simplify the internship
application process by allowing users to organize, manage, and track
their applications in one centralized dashboard.

InternTrack was developed as an independent software engineering
project to gain hands-on experience in full-stack development,
relational databases, cloud infrastructure, and version control.


## Application Preview

![InternTrack Dashboard](dashboard.png)

*InternTrack dashboard displaying sample internship applications.*

## Features

- Add, view, update, and delete internship applications.
- Track company names, job positions, and application statuses.
- Manage application statuses:
  - Pending
  - Applied
  - Interviewing
  - Offer
  - Rejected
- Store application records in a cloud-hosted PostgreSQL database.
- Maintain persistent data across application restarts.
- Manage database credentials through environment variables.
- Provide a clean, user-friendly web interface.

## Technology Stack

| Category | Technologies |
|----------|-------------|
| Frontend | HTML, CSS, Jinja2 |
| Backend | Python, Flask |
| Database | PostgreSQL, SQLite |
| Database Driver | Psycopg |
| Cloud Database | Neon |
| Web Server | Gunicorn |
| Version Control | Git, GitHub |
| Development Environment | Visual Studio Code |
| Deployment Platform | Render (initial version) |

## System Architecture

InternTrack follows a client-server architecture that separates
the presentation layer, application logic, and database storage.

```text
+---------------------------+
|       User Interface      |
|     HTML / CSS / Jinja2   |
+-------------+-------------+
              |
       HTTP GET / POST
              |
+-------------v-------------+
|       Flask Backend       |
|      Application Logic    |
|      CRUD Operations      |
+-------------+-------------+
              |
         SQL Queries
              |
+-------------v-------------+
|     PostgreSQL Database   |
|        Hosted on Neon     |
+---------------------------+
```

## Database Design

The application uses a relational database to store and manage
internship records.

### Applications Table

| Column | Data Type | Description |
|--------|-----------|-------------|
| id | INTEGER | Auto-generated primary key |
| company | TEXT | Company name |
| position | TEXT | Internship or job title |
| status | TEXT | Current application status |

## Database Migration

InternTrack was initially developed using SQLite before transitioning
to PostgreSQL to support cloud-based persistent storage.

A custom Python migration script was developed using the
Extract, Transform, Load (ETL) process.

- Extracted existing application records from SQLite.
- Prepared records for PostgreSQL insertion.
- Implemented a destination-table check to prevent duplicate migrations.
- Transferred records using parameterized SQL statements.
- Verified the number of migrated records.
- Preserved the original SQLite database.

## Security Practices

- Database credentials are stored in environment variables.
- Sensitive configuration files are excluded from version control.
- Parameterized SQL queries help prevent SQL injection.
- Application status updates are validated on the backend.

The current version is intended for local, single-user use.
Authentication and user-specific authorization are planned
for future development.

## Project Structure

```text
InternTrack/
|
|-- static/
|   |-- style.css
|
|-- templates/
|   |-- index.html
|
|-- app.py
|-- database.py
|-- migrate_data.py
|-- requirements.txt
|-- .gitignore
|-- README.md
```

## Getting Started

### Prerequisites

- Python 3
- Git
- A PostgreSQL database
- A Neon account if using Neon for database hosting

## Software Development Workflow

This project uses Git and GitHub to manage source code and
incremental feature development.

Development practices include:

- Feature branching
- Staging and reviewing code changes
- Descriptive commit messages
- Remote repository management
- Dependency management
- Database migration and verification
- Manual functional testing

## Future Improvements

- [ ] User registration and authentication
- [ ] Secure password hashing and session management
- [ ] User-specific internship dashboards
- [ ] Search, filtering, and sorting
- [ ] Application analytics and visualizations
- [ ] External internship API integration
- [ ] Application deadline reminders
- [ ] Automated unit and integration testing
- [ ] Docker containerization
- [ ] CI/CD pipelines
- [ ] Secure cloud deployment

## Learning Outcomes

Through the development of InternTrack, I gained practical
experience in:

- Full-stack web application development
- Backend programming with Python and Flask
- Relational database design and SQL
- Cloud-hosted PostgreSQL integration
- Database migration and ETL processes
- HTTP request handling
- Environment-based credential management
- Git and GitHub development workflows
- Application debugging and troubleshooting

## Author

**Mikaria Hunt**

Computer Science Student | University of North Carolina at Charlotte

Interests: Software Engineering, Backend Development,
Full-Stack Development, Artificial Intelligence, and DevOps.

GitHub: [MKHunt-bit](https://github.com/MKHunt-bit)

---

InternTrack is an independent software engineering project
under active development.

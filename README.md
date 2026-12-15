# MediCare HMS

A reliability-focused Hospital Management System developed
using Django as part of the Total Quality Management (TQM)
academic project at Amrapali University.

## Project Information

| Parameter | Details |
|---|---|
| Project | MediCare Hospital Management System |
| Developer | Amit Suyal |
| University | Amrapali University |
| Programme | B.Tech |
| Course | BBAT104 - Total Quality Management |
| Quality Objective | Q01 - Improve Reliability |
| Development Branch | medicare-v2 |
| Project Status | Academic Prototype |

## Overview

MediCare HMS is a modular web-based hospital management
system designed to simplify outpatient department (OPD)
operations while improving data integrity, operational
reliability, accountability and recoverability.

The system supports patient registration, direct doctor
assignment, clinical consultation, prescription management,
billing, audit logging and database backup and recovery.

The primary objective is to prevent operational failures
through validation, database constraints, role-based access
control, atomic transactions and recovery mechanisms.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Backend programming |
| Django 5.2.20 | Web application framework |
| SQLite | Relational database |
| HTML5 | User interface structure |
| CSS3 | User interface styling |
| Django Templates | Server-side rendering |
| Django Authentication | Authentication and authorization |
| Django ORM | Database operations |
| Django Test Framework | Automated testing |
| Git and GitHub | Version control |

## User Roles

### Administrator

- Monitor hospital operations.
- View patient and doctor information.
- Monitor appointments and billing.
- Access the reliability dashboard.
- Review audit logs and reliability events.
- Create verified database backups.
- Monitor process performance indicators.

### Receptionist

- Register and update patients.
- Search existing patient records.
- Assign patients directly to doctors.
- Cancel active patient assignments.
- View generated bills.
- Record patient payments.

### Doctor

- View assigned patients.
- Access relevant patient consultation history.
- Record symptoms and diagnosis.
- Create prescriptions.
- Complete consultations.

Doctor and department master data and user accounts are
managed through the Django administration interface by
authorized administrative personnel.

## OPD Workflow

```mermaid
flowchart TD
    A[Patient Arrives] --> B[Receptionist Searches Patient]
    B --> C{Patient Exists?}
    C -->|No| D[Register Patient]
    C -->|Yes| E[Select Existing Patient]
    D --> E
    E --> F[Assign Patient to Doctor]
    F --> G[Doctor Waiting Queue]
    G --> H[Clinical Consultation]
    H --> I[Record Diagnosis]
    I --> J[Prescription if Required]
    J --> K[Automatic Bill Generation]
    K --> L[Receptionist Records Payment]
    L --> M[Visit Completed]
```

The application follows a walk-in OPD model. Manual doctor
scheduling and appointment slot selection are not required
for new patient assignments.

## Core Features

### Patient Management

- Automatic generation of unique hospital patient IDs.
- Patient registration and search.
- Patient information validation.
- Exact duplicate prevention.
- Potential duplicate detection.
- Support for shared family phone numbers.
- Protection of referenced patient records.

### Doctor Management

- Doctor profiles.
- Department management.
- Specialization and registration information.
- Consultation fee management.
- Active and inactive doctor status.

### Patient Assignment

- Direct assignment to an active doctor.
- Automatic assignment timestamp.
- Doctor-specific patient queue.
- Prevention of duplicate active assignments.
- Controlled assignment cancellation.

### Clinical Consultation

- Doctor-specific access restrictions.
- Symptoms and diagnosis recording.
- Optional prescription generation.
- Relevant consultation history.
- Atomic consultation completion.
- Automatic bill generation.

### Billing

- Consultation fee-based billing.
- Pending and paid bill states.
- Payment timestamps.
- Prevention of repeated payments.
- Payment audit records.

## Quality Objective: Improve Reliability

The project implements preventive and recovery controls
to reduce operational failures and maintain consistent
hospital records.

| Failure Mode | Reliability Control |
|---|---|
| Exact duplicate patient | Database unique constraint |
| Potential duplicate patient | Application-level validation |
| Duplicate active assignment | Conditional unique constraint |
| Invalid patient information | Model and form validation |
| Unauthorized access | Backend role-based authorization |
| Partial consultation save | Atomic database transactions |
| Duplicate payment | Conditional status update |
| Untraceable operations | Audit logging |
| Accidental data loss | Database backup and restoration |

## Reliability Dashboard

The administrator reliability dashboard provides:

- Recorded prevented failures.
- Audit record count.
- Completed consultations.
- Successful payments.
- Process performance indicators.
- Recent reliability events.
- Recent audit logs.
- Database backup creation.

### Process Performance Indicators

| KPI | Measurement |
|---|---|
| Clinical turnaround | Consultation completion minus assignment time |
| Billing turnaround | Payment time minus bill creation time |
| Total visit duration | Payment time minus patient assignment time |

All indicators are calculated using recorded database
timestamps. Missing observations are displayed as
insufficient data rather than fabricated measurements.

Clinical turnaround includes time spent waiting for
consultation.

## System Architecture

```mermaid
flowchart TD
    A[Administrator] --> D[Web Interface]
    B[Receptionist] --> D
    C[Doctor] --> D

    D --> E[Django URL Routing]
    E --> F[Authentication and RBAC]
    F --> G[Application Views and Forms]
    G --> H[Business Logic and Services]
    H --> I[Django ORM]
    I --> J[(SQLite Database)]

    H --> K[Audit Logging]
    H --> L[Reliability Events]
    K --> J
    L --> J

    J --> M[Backup and Recovery Service]
    M --> N[(Verified Backup Files)]
```

The application uses a modular architecture with separation
between presentation, business logic, authorization and
data persistence.

## Project Structure

```text
MediCare-HMS/
├── apps/
│   ├── accounts/
│   ├── patients/
│   ├── doctors/
│   ├── appointments/
│   ├── encounters/
│   ├── prescriptions/
│   ├── billing/
│   ├── reliability/
│   ├── opd/
│   └── quality/
├── config/
├── templates/
├── static/
├── docs/
├── tests/
├── manage.py
├── requirements.txt
├── ATTRIBUTION.md
├── LICENSE
├── NOTICE
└── README.md
```

The opd and quality packages are retained within the
modular project structure. The operational workflow and
reliability functionality are implemented across the
dedicated application modules.

Local databases, virtual environments, backups and logs
are excluded from version control.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone -b medicare-v2 \
https://github.com/Amit021020/BBAT104_TQM_AU-24-7632.git

cd BBAT104_TQM_AU-24-7632
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply Database Migrations

```bash
python manage.py migrate
```

### 5. Initialize Application Roles

```bash
python manage.py setup_roles
```

### 6. Create a Django Superuser

```bash
python manage.py createsuperuser
```

### 7. Start the Application

```bash
python manage.py runserver
```

### 8. Configure Application Users

Open the Django administration panel and create users
with the appropriate group memberships:

- Administrator
- Receptionist
- Doctor

Create departments and doctor profiles before assigning
patients to doctors.

Doctor accounts must have an associated doctor profile.

Django superuser status alone does not replace application
role membership.

## Application URLs

| Page | URL |
|---|---|
| Login | http://127.0.0.1:8000/accounts/login/ |
| Dashboard | http://127.0.0.1:8000/ |
| Patients | http://127.0.0.1:8000/patients/ |
| Doctors | http://127.0.0.1:8000/doctors/ |
| Appointments | http://127.0.0.1:8000/appointments/ |
| Billing | http://127.0.0.1:8000/billing/ |
| Reliability | http://127.0.0.1:8000/reliability/ |
| Django Admin | http://127.0.0.1:8000/admin/ |

Access to individual pages depends on user permissions.

## Database Backup and Recovery

Database backups are created using SQLite's native backup
mechanism.

Each successful backup is checked using:

- SQLite integrity_check.
- SQLite foreign_key_check.

Backups can be created from the administrator reliability
dashboard.

### Restore a Backup

Stop the application before restoring a backup.

```bash
python manage.py restore_backup \
BACKUP_FILENAME.sqlite3 --confirm-offline
```

The restoration command creates a verified safety backup
of the current database before restoring the selected
backup.

Restoration replaces the current database state with the
selected historical state. Changes made after that backup
may be lost.

The offline confirmation flag is an operator confirmation,
not an automatic guarantee that all application processes
have stopped.

## Automated Testing

Run the complete test suite:

```bash
python manage.py test apps -v 2
```

Run concurrency tests separately:

```bash
python manage.py test \
apps.reliability.test_concurrency -v 2
```

### Verified Test Results

Recorded on December 15, 2026.

| Test Category | Passed |
|---|---:|
| Authentication and authorization | 7 |
| Patient management | 12 |
| Patient assignment | 9 |
| Consultation and billing | 10 |
| Reliability and recovery | 15 |
| Concurrency | 2 |
| Total | 55 |

```text
Ran 55 tests in 10.634s

OK
```

Test pass rate: 100% of the executed test suite.

This does not imply that the application is free from
all possible failures.

### Concurrency Verification

| Scenario | Observed Result |
|---|---|
| Concurrent duplicate registration | One success, one database lock |
| Concurrent patient assignment | One success, one rejection |
| Duplicate patient records created | 0 additional duplicates |
| Active assignments created | 1 |

These tests exercise concurrent database operations rather
than simultaneous browser requests.

### Backup Recovery Verification

| Measurement | Observed Result |
|---|---|
| Backup size | 248 KB |
| Backup integrity | Passed |
| Patient records before simulated loss | 2 |
| Patient records after simulated loss | 0 |
| Patient records after recovery | 2 |
| Recovered patient records | 100% in this experiment |
| Original hospital database | Unchanged |

### Restoration Command Verification

| Measurement | Observed Result |
|---|---|
| Original patient records | 2 |
| Modified patient records | 2 |
| Recovered patient records | 2 |
| Restoration audit records | 1 |
| Database integrity | Passed |
| Management command verification | Passed |

Recovery experiments were performed using isolated
temporary databases to protect the original database.

## Security and Data Integrity

- Django authentication.
- Password hashing through Django.
- Backend role-based access control.
- CSRF protection for application forms.
- Session expiration.
- Database constraints.
- Controlled workflow transitions.
- Atomic transactions.
- Audit logging.
- Doctor-specific clinical access.

Only synthetic patient data should be used in this
academic prototype.

## Continuous Quality Improvement

The project applies Total Quality Management principles
through:

- Failure Mode and Effects Analysis (FMEA).
- Root Cause Analysis (RCA).
- Corrective and Preventive Action (CAPA).
- Plan-Do-Check-Act (PDCA).
- Automated regression testing.
- Process performance measurement.
- Backup and recovery verification.

An identified weakness in duplicate patient detection
was addressed by adding potential duplicate validation
and five additional automated regression tests.

## Known Limitations

- SQLite is intended for the current academic prototype
  and has limitations under heavy concurrent workloads.
- Potential duplicate detection is application-level
  validation and is not fully race-condition protected.
- Legitimate patients with matching identity details
  may require manual verification.
- Existing conflicting patient records require review.
- The system currently follows a walk-in OPD workflow
  rather than future appointment scheduling.
- Historical schedule structures remain for compatibility.
- Restoration may be blocked if the current database
  fails safety-backup integrity verification.
- Local backups do not protect against physical disk
  failure or site-wide disasters.
- Audit logs are not an immutable external audit system.
- The system has not undergone production security,
  scalability or regulatory compliance certification.

## Future Improvements

- PostgreSQL migration for improved concurrency.
- Controlled duplicate patient reconciliation.
- Off-site and encrypted backup storage.
- Recovery from structurally damaged databases.
- Automated deployment and continuous integration.
- Production security hardening.
- Expanded integration and browser-level testing.

## Attribution

This repository retains its original attribution and
licensing documentation.

Refer to:

- ATTRIBUTION.md
- LICENSE
- NOTICE

The current MediCare HMS implementation is a Django-based
academic prototype and is not an official Bahmni release.

## Developer

**Amit Suyal**

B.Tech, Amrapali University

GitHub: https://github.com/Amit021020

## Disclaimer

This software is developed for academic demonstration
and Total Quality Management evaluation.

It is not intended for production clinical use and does
not claim NABH accreditation, ABDM certification or
medical regulatory compliance.


# Software Requirements Specification

## MediCare Hospital Management System

| Document Property | Details |
|---|---|
| Version | 1.0 |
| Author | Amit Suyal |
| University | Amrapali University |
| Course | BBAT104 - Total Quality Management |
| Quality Goal | Q01 - Improve Reliability |
| System Type | Academic Web Application |
| Date | 15 December 2026 |

## 1. Introduction

### 1.1 Purpose

This document defines the functional, non-functional,
data, security and reliability requirements of MediCare HMS.

The system aims to improve the reliability of outpatient
hospital operations through error prevention, controlled
workflow transitions, data integrity, accountability and
database recovery.

### 1.2 Intended Audience

- Academic project evaluators
- Software developers
- Hospital administrators
- Receptionists
- Doctors
- Quality management personnel

### 1.3 Definitions

| Term | Meaning |
|---|---|
| HMS | Hospital Management System |
| OPD | Outpatient Department |
| UHID | Unique Hospital Identification |
| RBAC | Role-Based Access Control |
| KPI | Key Performance Indicator |
| TAT | Turnaround Time |
| FMEA | Failure Mode and Effects Analysis |
| RCA | Root Cause Analysis |
| CAPA | Corrective and Preventive Action |
| PDCA | Plan-Do-Check-Act |
| ORM | Object Relational Mapping |

## 2. Overall Description

### 2.1 Product Perspective

MediCare HMS is a modular Django web application using
a relational SQLite database.

The system integrates patient registration, doctor
assignment, clinical consultation, billing and
reliability monitoring.

### 2.2 Product Objectives

- Prevent duplicate patient registration.
- Prevent invalid patient assignments.
- Protect clinical information from unauthorized access.
- Maintain consistent clinical and billing records.
- Record important operational activities.
- Support verified database backup and recovery.
- Measure operational turnaround times.

### 2.3 Operating Environment

- Python 3.14
- Django 5.2.20
- SQLite
- HTML and CSS
- Modern web browser
- Linux development environment

### 2.4 Application Modules

| Module | Responsibility |
|---|---|
| accounts | Authentication and authorization |
| patients | Patient identity and registration |
| doctors | Department and doctor management |
| appointments | Walk-in assignment and queue |
| encounters | Clinical consultation |
| prescriptions | Prescription persistence |
| billing | Bill and payment management |
| reliability | Audit, incidents, KPIs and recovery |

## 3. Scope and Prioritisation

### P0 - Core Implemented Scope

- Authentication and role-based access
- Patient registration and UHID
- Department and doctor management
- Direct walk-in patient assignment
- Doctor waiting queue
- Clinical encounter
- Basic billing and payment
- Audit logging
- Database backup and restoration

### P1 - Connected Implemented Scope

- Prescription recording
- Doctor-specific consultation history
- Reliability dashboard
- Process turnaround indicators
- Potential duplicate detection

### P1 - Deferred Scope

- Future appointment scheduling
- Laboratory orders and results
- Complete longitudinal patient timeline
- Patient notifications

### P2 - Future Hospital Operations

- Inpatient management
- Bed allocation
- Pharmacy
- Nursing management
- Insurance processing

### P3/P4 - Future Enterprise Scope

- Multi-hospital deployment
- ABDM interoperability
- FHIR integration
- Advanced hospital information exchange

### Scope Deviation

The baseline academic guidelines recommend appointment
scheduling and slot management.

This implementation deliberately uses direct walk-in
assignment to reduce complexity and focus on reliability.

Historical scheduling structures remain in the database
but are not exposed through the operational interface.

## 4. User Classes

### Administrator

Monitors operations, reliability indicators, audit logs
and database backups.

### Receptionist

Registers patients, assigns doctors, cancels assignments
and records payments.

### Doctor

Views assigned patients, records consultations,
prescriptions and relevant clinical history.

### Technical Superuser

Manages user accounts, groups and hospital master data
through Django administration.

Superuser status does not automatically replace
application role membership.

## 5. Functional Requirements

### 5.1 Authentication and Authorization

| Requirement ID | Software Requirement | Priority |
|---|---|---|
| SR-AUT-001 | The system shall authenticate registered users using valid credentials. | P0 |
| SR-AUT-002 | The system shall restrict protected pages to authenticated users. | P0 |
| SR-AUT-003 | The system shall enforce role permissions on the server. | P0 |
| SR-AUT-004 | The system shall support secure logout. | P0 |
| SR-AUT-005 | The system shall record login, logout and failed authentication events. | P0 |

### 5.2 Patient Management

| Requirement ID | Software Requirement | Priority |
|---|---|---|
| SR-PAT-001 | The system shall generate a unique internal UHID for each patient. | P0 |
| SR-PAT-002 | The system shall allow receptionists to register patients. | P0 |
| SR-PAT-003 | The system shall support searching existing patient records. | P0 |
| SR-PAT-004 | The system shall validate required patient information. | P0 |
| SR-PAT-005 | The system shall reject future dates of birth. | P0 |
| SR-PAT-006 | The system shall require a valid ten-digit phone number. | P0 |
| SR-PAT-007 | The system shall reject exact duplicate patient identities. | P0 |
| SR-PAT-008 | The system shall reject potential duplicates matching normalized name and either phone or date of birth. | P1 |
| SR-PAT-009 | The system shall permit shared phone numbers for patients with distinct names. | P1 |
| SR-PAT-010 | The system shall allow authorized patient information updates. | P0 |
| SR-PAT-011 | The system shall protect patient records referenced by dependent clinical or assignment records. | P0 |

### 5.3 Doctor Management

| Requirement ID | Software Requirement | Priority |
|---|---|---|
| SR-DOC-001 | The system shall maintain department records. | P0 |
| SR-DOC-002 | The system shall maintain doctor profiles linked to user accounts. | P0 |
| SR-DOC-003 | The system shall maintain unique doctor registration numbers. | P0 |
| SR-DOC-004 | The system shall reject negative consultation fees. | P0 |
| SR-DOC-005 | The system shall restrict new assignments to active doctors with active users and departments. | P0 |

### 5.4 Appointment and Assignment

| Requirement ID | Software Requirement | Priority |
|---|---|---|
| SR-APT-001 | The system shall allow receptionists to assign registered patients directly to doctors. | P0 |
| SR-APT-002 | The system shall record the assignment/check-in timestamp. | P0 |
| SR-APT-003 | The system shall prevent multiple active waiting assignments for the same patient. | P0 |
| SR-APT-004 | The system shall reject assignments involving inactive patients. | P0 |
| SR-APT-005 | The system shall display assigned patients to their respective doctors. | P0 |
| SR-APT-006 | The system shall allow authorized cancellation of eligible assignments. | P0 |
| SR-APT-007 | The system shall reject invalid assignment state transitions. | P0 |
| SR-APT-008 | The system shall allow reassignment after cancellation of an active assignment. | P0 |

### 5.5 Clinical Consultation

| Requirement ID | Software Requirement | Priority |
|---|---|---|
| SR-CLN-001 | The system shall restrict consultation to the assigned doctor. | P0 |
| SR-CLN-002 | The system shall require symptoms and diagnosis before consultation completion. | P0 |
| SR-CLN-003 | The system shall support optional clinical notes. | P0 |
| SR-CLN-004 | The system shall support optional prescription recording. | P1 |
| SR-CLN-005 | The system shall prevent duplicate encounters for an appointment. | P0 |
| SR-CLN-006 | The system shall record consultation completion time. | P0 |
| SR-CLN-007 | The system shall preserve previous encounters. | P0 |
| SR-CLN-008 | The system shall display relevant previous encounters within doctor-specific access restrictions. | P1 |
| SR-CLN-009 | The system shall complete consultation, optional prescription and bill creation atomically. | P0 |

### 5.6 Billing and Payment

| Requirement ID | Software Requirement | Priority |
|---|---|---|
| SR-BIL-001 | The system shall generate a bill when a consultation is completed. | P0 |
| SR-BIL-002 | The system shall derive the bill amount from the assigned doctor's consultation fee. | P0 |
| SR-BIL-003 | The system shall initialize generated bills with pending status. | P0 |
| SR-BIL-004 | The system shall allow receptionists to mark pending bills as paid. | P0 |
| SR-BIL-005 | The system shall prevent duplicate payments. | P0 |
| SR-BIL-006 | The system shall record payment time and responsible user. | P0 |
| SR-BIL-007 | The system shall reject negative bill amounts. | P0 |
| SR-BIL-008 | The system shall preserve consistency between payment status and payment information. | P0 |

### 5.7 Reliability and Recovery

| Requirement ID | Software Requirement | Priority |
|---|---|---|
| SR-REL-001 | The system shall record important operational actions in audit logs. | P0 |
| SR-REL-002 | The system shall record supported operational failure and prevention events. | P0 |
| SR-REL-003 | The system shall restrict reliability dashboard access to administrators. | P0 |
| SR-REL-004 | The system shall allow administrators to create database backups. | P0 |
| SR-REL-005 | The system shall verify backup database integrity. | P0 |
| SR-REL-006 | The system shall verify backup foreign key integrity. | P0 |
| SR-REL-007 | The system shall provide an offline database restoration command. | P0 |
| SR-REL-008 | The system shall require explicit offline confirmation before restoration. | P0 |
| SR-REL-009 | The system shall create a safety backup before replacing the current database. | P0 |
| SR-REL-010 | The system shall record successful restoration events. | P0 |
| SR-REL-011 | The system shall calculate clinical turnaround from recorded timestamps. | P1 |
| SR-REL-012 | The system shall calculate billing turnaround from recorded timestamps. | P1 |
| SR-REL-013 | The system shall calculate total visit duration from recorded timestamps. | P1 |
| SR-REL-014 | The system shall avoid reporting fabricated KPI values when observations are unavailable. | P1 |

## 6. Non-Functional Requirements

| ID | Category | Requirement | Verification |
|---|---|---|---|
| NFR-001 | Reliability | Exact duplicate patient identities shall be protected by database constraints. | Duplicate tests |
| NFR-002 | Reliability | Concurrent requests shall not create multiple active waiting assignments for one patient. | Concurrency test |
| NFR-003 | Integrity | Critical multi-step clinical and payment operations shall use atomic transactions. | Rollback tests |
| NFR-004 | Security | Authorization shall be enforced on protected backend views and critical services. | Role tests |
| NFR-005 | Security | Passwords shall be stored using Django password hashing. | Configuration inspection |
| NFR-006 | Security | Application forms shall use CSRF protection. | Template inspection |
| NFR-007 | Security | User sessions shall expire after the configured inactivity period. | Session configuration |
| NFR-008 | Recoverability | A valid backup shall restore the original tested patient information. | Isolated recovery experiment |
| NFR-009 | Auditability | Supported audit records shall preserve action, module, timestamp and user where available. | Audit inspection |
| NFR-010 | Maintainability | Application responsibilities shall be separated into modules. | Source inspection |
| NFR-011 | Privacy | Academic demonstrations shall use synthetic patient data. | Dataset review |
| NFR-012 | Testability | Critical workflows shall have repeatable automated regression tests. | Django test suite |
| NFR-013 | Usability | Invalid inputs shall produce understandable validation messages. | UI demonstration |
| NFR-014 | Portability | The prototype shall be installable using documented Python dependencies. | Setup verification |

## 7. Role-Permission Matrix

| Operation | Administrator | Receptionist | Doctor |
|---|---|---|---|
| Login and logout | Yes | Yes | Yes |
| View operational dashboard | Yes | Yes | Limited |
| View patient list | Yes | Yes | No |
| Register patient | No | Yes | No |
| Edit patient | No | Yes | No |
| View doctor list | Yes | Yes | No |
| View appointments | Yes | Yes | Own assignments |
| Assign patient | No | Yes | No |
| Cancel eligible assignment | No | Yes | No |
| Perform consultation | No | No | Own assignments |
| Record prescription | No | No | Own assignments |
| View clinical history | No | No | Restricted |
| View bills | Yes | Yes | No |
| Record payment | No | Yes | No |
| View reliability dashboard | Yes | No | No |
| Create database backup | Yes | No | No |

User management and technical administration require
appropriate Django administration privileges.

## 8. Business Rules

- BR-001: Each patient has a unique internal UHID.
- BR-002: Patient names are normalized for duplicate checks.
- BR-003: A patient cannot have multiple waiting assignments.
- BR-004: Inactive patients and doctors cannot receive new assignments.
- BR-005: Only the assigned doctor can complete a consultation.
- BR-006: Consultation requires symptoms and diagnosis.
- BR-007: Each appointment can have at most one encounter.
- BR-008: Each encounter can have at most one prescription record.
- BR-009: Each encounter can have at most one bill.
- BR-010: A paid bill cannot be paid again.
- BR-011: Clinical completion and bill creation must succeed together.
- BR-012: Restoration requires a valid backup and offline confirmation.
- BR-013: Historical records referenced by dependent objects are protected.

## 9. Workflow States

### Appointment

New walk-in assignment -> CHECKED_IN (Waiting)

CHECKED_IN -> COMPLETED

CHECKED_IN -> CANCELLED

BOOKED is retained as a legacy state.

Eligible legacy BOOKED records may be cancelled.

Completed and cancelled assignments are terminal states
within the current operational workflow.

### Bill

PENDING -> PAID

Repeated payment and unsupported reverse transitions
are not available through the current workflow.

## 10. Data Requirements

| Entity | Purpose |
|---|---|
| User | Authentication identity |
| Group | Application role membership |
| Patient | Patient identity and demographics |
| Department | Hospital department |
| Doctor | Doctor profile and consultation fee |
| DoctorSchedule | Historical scheduling compatibility |
| Appointment | Patient assignment and visit status |
| Encounter | Clinical consultation record |
| Prescription | Medicines and instructions |
| Bill | Consultation charge and payment state |
| AuditLog | Operational accountability |
| ReliabilityEvent | Failure and prevention evidence |

The system uses internal patient identifiers rather than
Aadhaar or ABHA as database primary identifiers.

## 11. External Interface Requirements

### User Interface

- Browser-based login
- Role-specific dashboards
- Patient registration and search
- Doctor directory
- Assignment interface
- Consultation interface
- Billing interface
- Reliability dashboard

### Software Interface

- Django ORM
- SQLite database
- Django authentication
- SQLite native backup interface

No external hospital, payment gateway or ABDM integration
is implemented.

## 12. Quality Performance Indicators

### KPI-001: Clinical Turnaround Time

Consultation completion timestamp minus assignment timestamp.

Includes waiting and consultation duration.

### KPI-002: Billing Turnaround Time

Payment timestamp minus bill creation timestamp.

### KPI-003: Total Visit Duration

Payment timestamp minus patient assignment timestamp.

Indicators are calculated in minutes from available valid
observations. Negative intervals are excluded.

No hospital performance baseline or improvement percentage
is claimed without measured evidence.

## 13. Acceptance Criteria

| ID | Acceptance Criterion |
|---|---|
| AC-001 | Valid users can authenticate and unauthorized operations are rejected. |
| AC-002 | Exact duplicate patient registration is prevented. |
| AC-003 | Supported potential duplicate cases are rejected. |
| AC-004 | Concurrent duplicate registration creates no more than one matching record. |
| AC-005 | Concurrent assignment creates no more than one active assignment. |
| AC-006 | Doctors cannot complete another doctor's consultation. |
| AC-007 | Failed clinical transactions do not leave partial records. |
| AC-008 | Duplicate payment attempts are rejected. |
| AC-009 | Backup integrity checks succeed for valid backups. |
| AC-010 | Modified patient information is restored in an isolated database. |
| AC-011 | Successful restoration produces an audit record. |
| AC-012 | All automated regression tests pass. |

## 14. Recorded Verification Evidence

Verification performed on 15 December 2026.

- Automated tests executed: 55
- Automated tests passed: 55
- Concurrent registration: one success and one database lock
- Concurrent assignment: one success and one rejection
- Duplicate records prevented in the tested scenarios
- Backup integrity: Passed
- Patient records recovered: 2 of 2
- Restoration command verification: Passed
- Restoration audit records observed: 1

The recorded test pass rate applies only to the executed
test suite.

Individual requirement coverage will be documented in the
Requirements Traceability Matrix.

## 15. Constraints and Known Limitations

- SQLite has limited write concurrency.
- Potential duplicate validation is not fully protected
  against concurrent near-duplicate registration.
- Existing conflicting patient records require review.
- Recovery can be blocked if the current database fails
  safety-backup integrity verification.
- Offline confirmation is operator-controlled.
- Local backups do not protect against disk failure.
- Future appointment scheduling is not implemented.
- Clinical history is restricted rather than a complete
  hospital-wide patient timeline.
- Audit logs are not externally immutable.
- Production security and scalability are not certified.

## 16. Future Enhancements

- PostgreSQL database migration
- Duplicate patient reconciliation
- Encrypted off-site backups
- Recovery from structurally damaged databases
- Laboratory and pharmacy integration
- Appointment scheduling
- Expanded clinical timeline
- ABDM-compatible interoperability
- Automated CI/CD
- Browser-level integration testing

## 17. References

- Hospital Management System - Baseline Project Guidelines,
  Total Quality Management academic project.
- MediCare HMS source code and database migrations.
- Automated test and recovery verification results.
- Project README and stakeholder analysis.

This document describes an academic prototype and does
not claim clinical accreditation or regulatory compliance.


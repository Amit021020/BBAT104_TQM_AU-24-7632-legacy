# System Architecture

## Project Information

- Project: MediCare Hospital Management System
- Developer: Amit Suyal
- University: Amrapali University
- Course: BBAT104 - Total Quality Management
- Quality Objective: Q01 - Improve Reliability
- Version: 1.0

## 1. Architecture Overview

MediCare HMS follows a modular monolithic architecture
implemented using the Django web framework.

The application uses Django's Model-View-Template
(MVT) architectural pattern.

All application modules operate within a single Django
project and share a relational SQLite database.

The architecture separates presentation, request
processing, authorization, business logic, persistence
and reliability management.

## 2. Architecture Objectives

- Maintain separation of responsibilities.
- Reduce unnecessary coupling between modules.
- Prevent unauthorized operations.
- Maintain database consistency.
- Prevent invalid workflow transitions.
- Support operational auditability.
- Support database backup and recovery.
- Enable automated regression testing.
- Allow future functional expansion.

## 3. Architectural Layers

### 3.1 Presentation Layer

Technologies:

- HTML
- CSS
- Django Template Language
- Web browser

Responsibilities:

- Display role-specific dashboards.
- Present patient registration forms.
- Display doctor assignments.
- Collect clinical consultation information.
- Display billing and payment information.
- Display reliability indicators and audit records.
- Present validation errors and operation feedback.

The presentation layer does not act as the sole
authorization mechanism.

### 3.2 Request Processing Layer

Components:

- Django URL configuration
- Django middleware
- Django views
- Authentication sessions
- CSRF protection

Responsibilities:

- Route HTTP requests.
- Identify authenticated users.
- Apply request-level security controls.
- Process submitted forms.
- Return rendered HTML responses.

### 3.3 Authentication and Authorization Layer

Components:

- Django authentication framework
- User and Group models
- Application role definitions
- Role-based authorization decorators

Operational roles:

- Administrator
- Receptionist
- Doctor

Backend authorization is enforced independently
of sidebar visibility and interface restrictions.

Critical workflow services also perform relevant
role and ownership checks.

### 3.4 Application and Business Logic Layer

| Module | Responsibility |
|---|---|
| accounts | Authentication, authorization and dashboards |
| patients | Patient registration, validation and search |
| doctors | Doctor and department information |
| appointments | Walk-in assignment and status management |
| encounters | Consultation completion and clinical history |
| prescriptions | Prescription data persistence |
| billing | Bill creation and payment recording |
| reliability | Audit, failure events, KPIs and recovery |

Business logic is implemented through views, forms,
models and dedicated service functions where required.

### 3.5 Data Access Layer

Technology: Django Object Relational Mapper.

Responsibilities:

- Translate model operations into database queries.
- Maintain entity relationships.
- Apply model validation where invoked.
- Execute database transactions.
- Manage database schema through migrations.
- Retrieve operational and clinical records.

### 3.6 Database Layer

Technology: SQLite.

Database file: db.sqlite3.

Responsibilities:

- Persist patient identities.
- Maintain doctor and department information.
- Store appointments and clinical encounters.
- Store prescriptions and bills.
- Maintain audit and reliability records.
- Persist authentication and role information.

Database integrity is supported through primary keys,
foreign keys, unique constraints and check constraints.

### 3.7 Reliability and Recovery Layer

Components:

- Audit logging services
- Reliability event services
- KPI calculation functions
- SQLite backup utilities
- Database integrity verification
- Offline restoration management command

This layer supports operational monitoring and
recovery across the application.

## 4. Model-View-Template Architecture

### Model

Defines data structures, relationships, validation
and database constraints.

### View

Processes incoming requests, applies authorization,
invokes business operations and returns responses.

### Template

Presents application data and forms to users.

### Service Functions

Encapsulate critical operations such as:

- Patient persistence.
- Patient assignment.
- Assignment cancellation.
- Consultation completion.
- Payment recording.
- Audit logging.
- Backup and recovery.

Services supplement Django's MVT architecture.

## 5. Module Dependencies

| Module | Principal Dependencies |
|---|---|
| accounts | Django authentication, operational models, reliability |
| patients | Django ORM, accounts, reliability |
| doctors | Django authentication, accounts |
| appointments | Patients, doctors, accounts, reliability |
| encounters | Appointments, prescriptions, billing, accounts, reliability |
| prescriptions | Encounters |
| billing | Encounters, accounts, reliability |
| reliability | Django authentication, SQLite, appointment and billing data |

These dependencies describe functional collaboration
rather than independently deployed services.

## 6. Request Processing Sequence

1. User submits an HTTP request.
2. Django middleware processes the request.
3. URL routing selects the appropriate view.
4. Authentication and role checks are applied.
5. Submitted form data is validated where applicable.
6. Business logic executes the requested operation.
7. Django ORM interacts with the database.
8. Relevant audit or reliability events are recorded.
9. The view returns a response or rendered template.
10. The browser displays the result.

Invalid requests are rejected before protected
operations are permitted.

## 7. Reliability Architecture

### 7.1 Input Validation

Patient registration validates names, dates of birth,
phone numbers and duplicate identities.

Assignment validation checks patient availability,
doctor availability and visit reason.

Consultation requires symptoms and diagnosis.

### 7.2 Database Integrity

Database constraints prevent:

- Duplicate UHIDs.
- Exact duplicate patient identities.
- Multiple waiting assignments for one patient.
- Multiple encounters for one appointment.
- Multiple prescriptions for one encounter.
- Multiple bills for one encounter.
- Negative consultation fees.
- Negative bill amounts.
- Inconsistent payment metadata.

### 7.3 Transaction Management

Critical operations use atomic database transactions.

Consultation completion includes:

1. Appointment status transition.
2. Encounter creation.
3. Optional prescription creation.
4. Bill creation.
5. Audit recording.

If a failure occurs within the transaction, the
transaction is rolled back.

Payment recording also uses atomic transaction
management.

### 7.4 Workflow State Control

Appointment transitions:

CHECKED_IN -> COMPLETED

CHECKED_IN -> CANCELLED

Legacy BOOKED records may be cancelled where eligible.

Bill transition:

PENDING -> PAID

Conditional updates help prevent repeated completion
and duplicate payment operations.

### 7.5 Auditability

Supported operations produce audit records containing:

- User, where available.
- Action.
- Module.
- Record reference.
- Description.
- Timestamp.

Reliability events separately capture supported
failures and prevented errors.

### 7.6 Recovery

Administrators can create database backups.

The backup utility uses SQLite's native backup API.

Backup verification includes:

- Database integrity checking.
- Foreign key integrity checking.

Restoration is performed through an offline
management command with explicit confirmation.

A safety backup is created before restoration.

### 7.7 Operational Monitoring

The reliability dashboard presents:

- Recorded prevented errors.
- Audit information.
- Clinical turnaround time.
- Billing turnaround time.
- Total visit duration.
- Available database backups.

KPIs are derived from actual operational timestamps.

## 8. Security Architecture

The academic prototype uses:

- Django password hashing.
- Session-based authentication.
- Server-side role authorization.
- CSRF protection.
- ORM-based database access.
- Doctor-specific clinical access restrictions.
- Protected backup operations.
- Git exclusions for database files and secrets.

The configured session lifetime is 1800 seconds.

Application roles are separate from Django
superuser privileges.

Production HTTPS, encryption at rest, immutable
audit storage and advanced security monitoring
are outside the verified implementation scope.

## 9. Deployment Architecture

Current deployment environment:

- Local Linux workstation.
- Python virtual environment.
- Django development server.
- SQLite database.
- Local backup directory.
- Browser-based client.

The system is maintained using Git and GitHub.

No cloud deployment, container orchestration,
load balancing or distributed service deployment
is claimed for the current implementation.

## 10. Architectural Decisions

| Decision | Rationale | Trade-off |
|---|---|---|
| Modular monolith | Simpler academic development and deployment | Modules share one runtime |
| Django | Built-in authentication, ORM and templates | Framework dependency |
| SQLite | Lightweight local database | Limited concurrent writes |
| Three operational roles | Reduced workflow complexity | Less granular staff separation |
| Walk-in assignment | Focus on reliable OPD workflow | No future slot booking |
| Atomic transactions | Prevent partial updates | Database locking under contention |
| Database constraints | Enforce critical integrity rules | Schema changes require migrations |
| Local verified backups | Demonstrate recoverability | No protection from disk failure |
| Server-rendered templates | Simple frontend architecture | Limited client-side interactivity |

## 11. Architectural Limitations

- Single application deployment.
- Single local database.
- No high availability infrastructure.
- Limited concurrent write capacity.
- No external identity provider.
- No external payment gateway.
- No ABDM or FHIR integration.
- No automated off-site backups.
- No externally immutable audit storage.
- Recovery may fail when the current database cannot
  pass pre-restoration safety-backup verification.

## 12. Future Architecture

Potential future improvements:

- PostgreSQL migration.
- Production WSGI or ASGI server.
- Reverse proxy and HTTPS.
- Automated encrypted off-site backups.
- Centralized monitoring and logging.
- Continuous integration and deployment.
- Expanded hospital modules.
- Interoperability adapters.
- Stronger concurrency and recovery mechanisms.

These improvements are proposed and are not claimed
as implemented features.

## 13. Related Documents

- 01_Stakeholder_Analysis.md
- 02_SRS.md
- 05_Data_Dictionary.md
- diagrams/ER_Diagram.md
- diagrams/Architecture.md


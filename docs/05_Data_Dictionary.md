# Data Dictionary

## Project Information

- Project: MediCare Hospital Management System
- Developer: Amit Suyal
- University: Amrapali University
- Course: BBAT104 - Total Quality Management
- Quality Objective: Q01 - Improve Reliability
- Database: SQLite
- ORM: Django ORM
- Version: 1.0

## 1. Conventions

| Symbol | Meaning |
|---|---|
| PK | Primary Key |
| FK | Foreign Key |
| UK | Unique Key |
| NN | Not Null |
| NULL | Database null permitted |
| PROTECT | Prevent deletion through Django ORM |
| SET_NULL | Set reference to null on deletion |
| AUTO | Automatically generated |

Blank text fields permit empty strings and are not
necessarily nullable database columns.

Field types below represent Django model field types.

## 2. Patient

Table: patients_patient

Purpose: Maintain unique patient identities and demographics.

| Field | Data Type | Constraint / Default | Description |
|---|---|---|---|
| id | Auto-generated integer | PK | Internal patient key |
| uhid | CharField(35) | UK, NN, AUTO | Unique hospital identifier |
| full_name | CharField(150) | NN | Patient name |
| normalized_name | CharField(150) | NN | Normalized name for duplicate checks |
| date_of_birth | DateField | NN | Patient birth date |
| gender | CharField(1) | M/F/O | Gender |
| phone | CharField(10) | NN, validated | Contact number |
| address | TextField | Blank allowed | Patient address |
| is_active | BooleanField | True | Active patient indicator |
| created_at | DateTimeField | AUTO | Registration timestamp |
| updated_at | DateTimeField | AUTO | Last update timestamp |

### Constraints

- Unique UHID.
- Unique combination of normalized_name, date_of_birth
  and phone.
- Constraint name: prevent_duplicate_patient.

### Application Validation

- Patient name cannot be empty.
- Date of birth cannot be in the future.
- Phone must contain exactly ten ASCII digits.
- Name whitespace is normalized.
- Name matching uses case folding.
- Same normalized name and matching phone or birth date
  is rejected as a potential duplicate.

Potential duplicate detection is application-level
validation, not a database uniqueness constraint.

## 3. Department

Table: doctors_department

Purpose: Maintain hospital departments.

| Field | Data Type | Constraint / Default | Description |
|---|---|---|---|
| id | Auto-generated integer | PK | Department identifier |
| name | CharField(100) | UK, NN | Department name |
| description | TextField | Blank allowed | Department description |
| is_active | BooleanField | True | Availability indicator |

## 4. Doctor

Table: doctors_doctor

Purpose: Maintain doctor profiles and consultation charges.

| Field | Data Type | Constraint / Default | Description |
|---|---|---|---|
| id | Auto-generated integer | PK | Doctor identifier |
| user_id | OneToOneField | FK, UK, PROTECT | Authentication account |
| department_id | ForeignKey | FK, PROTECT | Associated department |
| specialization | CharField(100) | NN | Medical specialization |
| registration_number | CharField(50) | UK, NN | Professional registration |
| consultation_fee | DecimalField(10,2) | Minimum 0 | Consultation charge |
| is_active | BooleanField | True | Availability indicator |
| created_at | DateTimeField | AUTO | Profile creation time |

### Database Constraint

doctor_fee_non_negative:

consultation_fee >= 0

## 5. DoctorSchedule

Table: doctors_doctorschedule

Purpose: Preserve historical scheduling information.

Status: Legacy model, not part of active operational UI.

| Field | Data Type | Constraint / Default | Description |
|---|---|---|---|
| id | Auto-generated integer | PK | Schedule identifier |
| doctor_id | ForeignKey | FK, PROTECT | Associated doctor |
| date | DateField | NN | Scheduled date |
| start_time | TimeField | NN | Start time |
| end_time | TimeField | NN | End time |
| slot_duration | PositiveIntegerField | Default 15 | Slot duration in minutes |
| is_active | BooleanField | True | Schedule availability |

### Database Constraints

- valid_doctor_schedule_time:
  end_time must be greater than start_time.

- unique_doctor_schedule_start:
  doctor, date and start_time combination must be unique.

- valid_slot_duration:
  slot_duration must be between 5 and 120 minutes.

### Application Validation

Active schedules for the same doctor and date cannot
overlap when validated through the model save method.

## 6. Appointment

Table: appointments_appointment

Purpose: Maintain patient assignments and OPD visit status.

| Field | Data Type | Constraint / Default | Description |
|---|---|---|---|
| id | Auto-generated integer | PK | Appointment identifier |
| patient_id | ForeignKey | FK, PROTECT | Assigned patient |
| doctor_id | ForeignKey | FK, PROTECT | Assigned doctor |
| schedule_id | ForeignKey | FK, NULL, PROTECT | Historical schedule |
| slot_time | TimeField | NULL | Historical slot time |
| reason | CharField(250) | NN | Reason for visit |
| status | CharField(20) | CHECKED_IN | Assignment status |
| created_at | DateTimeField | AUTO | Creation timestamp |
| checked_in_at | DateTimeField | NULL | Assignment/check-in time |
| completed_at | DateTimeField | NULL | Consultation completion time |

### Status Values

| Value | Meaning |
|---|---|
| BOOKED | Legacy booking |
| CHECKED_IN | Waiting for consultation |
| COMPLETED | Consultation completed |
| CANCELLED | Assignment cancelled |

### Database Constraint

prevent_duplicate_active_assignment:

Only one appointment per patient may have CHECKED_IN
status at a given time.

### Application Validation

- Patient must be active for new assignments.
- Doctor must be active.
- Associated doctor account must be active.
- Associated department must be active.
- Visit reason must not be empty.
- Workflow services enforce supported status transitions.

## 7. Encounter

Table: encounters_encounter

Purpose: Store clinical consultation records.

| Field | Data Type | Constraint / Default | Description |
|---|---|---|---|
| id | Auto-generated integer | PK | Encounter identifier |
| appointment_id | OneToOneField | FK, UK, PROTECT | Associated appointment |
| symptoms | TextField | NN | Patient symptoms |
| diagnosis | TextField | NN | Clinical diagnosis |
| notes | TextField | Blank allowed | Additional clinical notes |
| created_at | DateTimeField | AUTO | Encounter creation time |

### Reliability Controls

- One encounter per appointment.
- Symptoms and diagnosis are required by the
  consultation workflow.
- Only the assigned doctor can complete consultation.
- Clinical completion and bill generation are atomic.

## 8. Prescription

Table: prescriptions_prescription

Purpose: Store prescribed medicines and instructions.

| Field | Data Type | Constraint / Default | Description |
|---|---|---|---|
| id | Auto-generated integer | PK | Prescription identifier |
| encounter_id | OneToOneField | FK, UK, PROTECT | Clinical encounter |
| medicines | TextField | NN | Prescribed medicines |
| instructions | TextField | Blank allowed | Usage instructions |
| created_at | DateTimeField | AUTO | Prescription creation time |

### Reliability Controls

- At most one prescription record per encounter.
- Prescription creation is optional.
- Medicines are stored as text, not individual drug items.
- No drug interaction checking is implemented.

## 9. Bill

Table: billing_bill

Purpose: Maintain consultation charges and payment status.

| Field | Data Type | Constraint / Default | Description |
|---|---|---|---|
| id | Auto-generated integer | PK | Bill identifier |
| encounter_id | OneToOneField | FK, UK, PROTECT | Associated encounter |
| amount | DecimalField(10,2) | Minimum 0 | Consultation charge |
| status | CharField(10) | PENDING | Payment status |
| created_at | DateTimeField | AUTO | Bill creation time |
| paid_at | DateTimeField | NULL | Payment timestamp |
| paid_by_id | ForeignKey | FK, NULL, PROTECT | User recording payment |

### Status Values

- PENDING: Payment has not been recorded.
- PAID: Payment has been recorded.

### Database Constraints

bill_amount_non_negative:

amount >= 0

valid_bill_payment_state:

- PENDING requires paid_at and paid_by to be null.
- PAID requires paid_at and paid_by to be non-null.

### Reliability Controls

- One bill per encounter.
- Duplicate payment attempts are rejected by the service.
- Payment updates are atomic.
- Payment recording does not represent payment gateway
  integration or automatic financial settlement.

## 10. AuditLog

Table: reliability_auditlog

Purpose: Maintain operational accountability.

| Field | Data Type | Constraint / Default | Description |
|---|---|---|---|
| id | Auto-generated integer | PK | Audit identifier |
| user_id | ForeignKey | FK, NULL, SET_NULL | Responsible user |
| action | CharField(20) | Defined choices | Operation category |
| module | CharField(100) | NN | Associated application |
| record_id | CharField(100) | Blank allowed | Textual record reference |
| description | TextField | NN | Operation description |
| timestamp | DateTimeField | AUTO, indexed | Operation time |

### Supported Actions

CREATE, UPDATE, DELETE, LOGIN, LOGOUT, ACCESS,
DENIED, BACKUP, RESTORE, ERROR.

Defined action choices do not imply that every possible
operation is automatically audited.

### Reliability Controls

- Audit records can remain after a user is deleted.
- Timestamp indexing supports audit retrieval.
- record_id is not a relational foreign key.
- Audit logs are not tamper-proof or externally immutable.

## 11. ReliabilityEvent

Table: reliability_reliabilityevent

Purpose: Store operational failures and prevention evidence.

| Field | Data Type | Constraint / Default | Description |
|---|---|---|---|
| id | Auto-generated integer | PK | Event identifier |
| event_type | CharField(100) | NN | Failure/event category |
| module | CharField(100) | NN | Associated application |
| description | TextField | NN | Event details |
| severity | CharField(10) | MEDIUM | Event severity |
| prevented | BooleanField | False | Prevention indicator |
| timestamp | DateTimeField | AUTO | Event occurrence time |

### Severity Values

- LOW
- MEDIUM
- HIGH

### Reliability Controls

Reliability events provide evidence for failure analysis,
error prevention monitoring and continuous improvement.

The model does not contain a direct foreign key to
patients, users or appointments.

## 12. Django Authentication Entities

These entities are provided by Django rather than
custom hospital application models.

| Table | Purpose |
|---|---|
| auth_user | User authentication and account information |
| auth_group | Role membership |
| auth_permission | Permission definitions |
| auth_user_groups | User-to-group relationships |
| auth_group_permissions | Group-to-permission relationships |
| auth_user_user_permissions | Direct user permissions |
| django_content_type | Model identity metadata |
| django_session | Session persistence |
| django_admin_log | Django administration activity |
| django_migrations | Applied migration history |

### Operational Roles

- Administrator
- Receptionist
- Doctor

Application role authorization is enforced through
group membership and backend authorization checks.

## 13. Database Integrity Constraints

| Constraint | Entity | Failure Prevented |
|---|---|---|
| prevent_duplicate_patient | Patient | Exact duplicate registration |
| doctor_fee_non_negative | Doctor | Negative consultation fee |
| valid_doctor_schedule_time | DoctorSchedule | Invalid schedule interval |
| unique_doctor_schedule_start | DoctorSchedule | Duplicate schedule start |
| valid_slot_duration | DoctorSchedule | Invalid slot duration |
| prevent_duplicate_active_assignment | Appointment | Duplicate waiting assignment |
| bill_amount_non_negative | Bill | Negative bill amount |
| valid_bill_payment_state | Bill | Inconsistent payment information |

Additional uniqueness is enforced through unique fields
and one-to-one relationships.

## 14. Foreign Key Deletion Policies

| Entity | Reference | Policy |
|---|---|---|
| Doctor | User | PROTECT |
| Doctor | Department | PROTECT |
| DoctorSchedule | Doctor | PROTECT |
| Appointment | Patient | PROTECT |
| Appointment | Doctor | PROTECT |
| Appointment | DoctorSchedule | PROTECT |
| Encounter | Appointment | PROTECT |
| Prescription | Encounter | PROTECT |
| Bill | Encounter | PROTECT |
| Bill | User recording payment | PROTECT |
| AuditLog | User | SET_NULL |

These policies describe Django ORM deletion behavior.

## 15. KPI Data Sources

| KPI | Start Field | End Field |
|---|---|---|
| Clinical turnaround | Appointment.checked_in_at | Appointment.completed_at |
| Billing turnaround | Bill.created_at | Bill.paid_at |
| Total visit duration | Appointment.checked_in_at | Bill.paid_at |

KPI values are derived from operational timestamps.

## 16. Database Recovery

The database is backed up using the SQLite native backup
interface.

Backup verification includes:

- SQLite integrity_check.
- SQLite foreign_key_check.
- Isolated restoration verification.
- Pre-restoration safety backup.

Backup files are stored outside the tracked source code.

## 17. Known Limitations

- SQLite has limited concurrent write capacity.
- Potential duplicate matching is not fully protected
  against concurrent near-duplicate registration.
- Some workflow requirements are enforced by services
  rather than database constraints.
- Model validation can be bypassed by direct SQL and
  certain bulk ORM operations.
- Historical scheduling fields remain in the schema.
- Local backups require additional off-site protection
  for production use.
- No real patient information should be used in the
  academic demonstration.


# Entity Relationship Diagram

## MediCare Hospital Management System

**Quality Objective:** Q01 - Improve Reliability

## Database ER Diagram

```mermaid
erDiagram

    USER }o--o{ GROUP : belongs_to
    GROUP }o--o{ PERMISSION : grants
    USER }o--o{ PERMISSION : receives

    USER ||--o| DOCTOR : has_profile
    DEPARTMENT ||--o{ DOCTOR : contains

    DOCTOR ||--o{ DOCTOR_SCHEDULE : historical_schedule
    DOCTOR ||--o{ APPOINTMENT : receives
    PATIENT ||--o{ APPOINTMENT : attends

    DOCTOR_SCHEDULE o|--o{ APPOINTMENT : legacy_reference

    APPOINTMENT ||--o| ENCOUNTER : produces
    ENCOUNTER ||--o| PRESCRIPTION : contains
    ENCOUNTER ||--o| BILL : generates

    USER o|--o{ BILL : records_payment
    USER o|--o{ AUDIT_LOG : performs

    USER {
        integer id PK
        string username UK
        string password
        string first_name
        string last_name
        string email
        boolean is_active
        boolean is_staff
        boolean is_superuser
        datetime last_login
        datetime date_joined
    }

    GROUP {
        integer id PK
        string name UK
    }

    PERMISSION {
        integer id PK
        string name
        integer content_type_id FK
        string codename
    }

    PATIENT {
        bigint id PK
        string uhid UK
        string full_name
        string normalized_name
        date date_of_birth
        string gender
        string phone
        text address
        boolean is_active
        datetime created_at
        datetime updated_at
    }

    DEPARTMENT {
        bigint id PK
        string name UK
        text description
        boolean is_active
    }

    DOCTOR {
        bigint id PK
        integer user_id FK,UK
        bigint department_id FK
        string specialization
        string registration_number UK
        decimal consultation_fee
        boolean is_active
        datetime created_at
    }

    DOCTOR_SCHEDULE {
        bigint id PK
        bigint doctor_id FK
        date date
        time start_time
        time end_time
        integer slot_duration
        boolean is_active
    }

    APPOINTMENT {
        bigint id PK
        bigint patient_id FK
        bigint doctor_id FK
        bigint schedule_id FK
        time slot_time
        string reason
        string status
        datetime created_at
        datetime checked_in_at
        datetime completed_at
    }

    ENCOUNTER {
        bigint id PK
        bigint appointment_id FK,UK
        text symptoms
        text diagnosis
        text notes
        datetime created_at
    }

    PRESCRIPTION {
        bigint id PK
        bigint encounter_id FK,UK
        text medicines
        text instructions
        datetime created_at
    }

    BILL {
        bigint id PK
        bigint encounter_id FK,UK
        decimal amount
        string status
        datetime created_at
        datetime paid_at
        integer paid_by_id FK
    }

    AUDIT_LOG {
        bigint id PK
        integer user_id FK
        string action
        string module
        string record_id
        text description
        datetime timestamp
    }

    RELIABILITY_EVENT {
        bigint id PK
        string event_type
        string module
        text description
        string severity
        boolean prevented
        datetime timestamp
    }
```

## Relationship Summary

| Parent | Child | Cardinality |
|---|---|---|
| User | Group | Many-to-many |
| Group | Permission | Many-to-many |
| User | Permission | Many-to-many |
| User | Doctor | One-to-zero-or-one |
| Department | Doctor | One-to-many |
| Doctor | DoctorSchedule | One-to-many |
| Patient | Appointment | One-to-many |
| Doctor | Appointment | One-to-many |
| DoctorSchedule | Appointment | Optional schedule reference |
| Appointment | Encounter | One-to-zero-or-one |
| Encounter | Prescription | One-to-zero-or-one |
| Encounter | Bill | One-to-zero-or-one |
| User | Bill | One-to-many, optional payer-recording user |
| User | AuditLog | One-to-many, optional actor |

## Reliability Design

1. Patient UHID is unique.
2. Exact duplicate patient identities are prevented.
3. Only one waiting assignment per patient is permitted.
4. Each appointment can have at most one encounter.
5. Each encounter can have at most one prescription.
6. Each encounter can have at most one bill.
7. Negative consultation fees and bills are prohibited.
8. Payment state must match payment metadata.
9. Protected foreign keys prevent deletion through Django
   when dependent records exist.
10. Audit records retain user references where available.

## Design Notes

- DoctorSchedule is retained for historical compatibility.
- New walk-in assignments do not require schedules.
- ReliabilityEvent is an independent event log.
- AuditLog.record_id is a textual reference, not a foreign key.
- User, Group and Permission are Django authentication models.
- Authentication junction tables and framework infrastructure
  tables are abstracted from this domain diagram.
- Nullable fields and database constraints are documented
  in the accompanying data dictionary.
- The encounter-to-bill relationship is optional at schema
  level, but bill creation is required by the consultation
  completion service.
- Primary key types follow Django model configuration and
  should be confirmed using actual database metadata.


# Requirements Traceability Matrix

## Project Information

- Project: MediCare Hospital Management System
- Developer: Amit Suyal
- University: Amrapali University
- Course: BBAT104 - Total Quality Management
- Quality Objective: Q01 - Improve Reliability
- Version: 1.0

## 1. Purpose

The Requirements Traceability Matrix establishes
relationships between stakeholder needs, software
requirements, implementation modules, database entities,
user interfaces and verification methods.

It supports requirement coverage analysis, change
management, reliability assessment and academic review.

## 2. Verification Classification

| Code | Meaning |
|---|---|
| AT | Automated test |
| CT | Concurrency test |
| SI | Source or configuration inspection |
| DB | Database constraint inspection |
| UI | Manual user interface verification |
| RE | Recovery experiment |
| RV | Review or additional verification required |

Verification methods identify how requirements are
evaluated.

The existence of a verification method does not
automatically establish that an individual requirement
has passed its verification.

## 3. Functional Requirements Traceability

Implementation paths are relative to the apps directory
unless otherwise specified.

### 3.1 Authentication and Authorization

| SRS ID | Stakeholder ID | Implementation | Database | Interface | Verification |
|---|---|---|---|---|---|
| SR-AUT-001 | SH-014 | accounts/views.py | User | Login | AT, UI |
| SR-AUT-002 | SH-014 | accounts/decorators.py | User, Session | Protected pages | AT |
| SR-AUT-003 | SH-014 | accounts/decorators.py | User, Group | Role-specific pages | AT |
| SR-AUT-004 | SH-014 | accounts/views.py | Session | Logout | AT, UI |
| SR-AUT-005 | SH-016 | accounts/signals.py | AuditLog | Reliability dashboard | SI, UI |

### 3.2 Patient Management

| SRS ID | Stakeholder ID | Implementation | Database | Interface | Verification |
|---|---|---|---|---|---|
| SR-PAT-001 | SH-001 | patients/models.py | Patient.uhid | Patient list | AT, DB |
| SR-PAT-002 | SH-002, SH-003 | patients/views.py | Patient | Registration form | AT, UI |
| SR-PAT-003 | SH-002 | patients/views.py | Patient | Patient search | SI, UI |
| SR-PAT-004 | SH-003 | patients/forms.py, models.py | Patient | Registration form | AT |
| SR-PAT-005 | SH-003 | patients/models.py | Patient.date_of_birth | Registration form | AT |
| SR-PAT-006 | SH-003 | patients/models.py | Patient.phone | Registration form | AT |
| SR-PAT-007 | SH-001 | patients/models.py | Patient unique constraint | Registration form | AT, CT, DB |
| SR-PAT-008 | SH-001 | patients/models.py, forms.py | Patient | Registration form | AT |
| SR-PAT-009 | SH-001, SH-003 | patients/models.py | Patient | Registration form | AT |
| SR-PAT-010 | SH-003 | patients/views.py, services.py | Patient | Edit patient | AT, UI |
| SR-PAT-011 | SH-001 | appointments/models.py | Patient, Appointment | ORM deletion protection | SI, DB, RV |

### 3.3 Doctor Management

| SRS ID | Stakeholder ID | Implementation | Database | Interface | Verification |
|---|---|---|---|---|---|
| SR-DOC-001 | SH-004 | doctors/models.py, admin.py | Department | Django admin | SI, UI |
| SR-DOC-002 | SH-004 | doctors/models.py, admin.py | Doctor, User | Django admin | SI, DB |
| SR-DOC-003 | SH-004 | doctors/models.py | Doctor.registration_number | Django admin | DB |
| SR-DOC-004 | SH-009 | doctors/models.py | Doctor.consultation_fee | Django admin | DB |
| SR-DOC-005 | SH-004 | appointments/models.py, forms.py | Doctor, User, Department | Assignment form | AT |

### 3.4 Appointment and Assignment

| SRS ID | Stakeholder ID | Implementation | Database | Interface | Verification |
|---|---|---|---|---|---|
| SR-APT-001 | SH-004 | appointments/views.py, services.py | Appointment | Assignment form | AT, UI |
| SR-APT-002 | SH-012 | appointments/services.py | Appointment.checked_in_at | Assignment workflow | AT, SI |
| SR-APT-003 | SH-005 | appointments/models.py, forms.py | Appointment unique constraint | Assignment form | AT, CT, DB |
| SR-APT-004 | SH-004 | appointments/models.py | Patient, Appointment | Assignment form | AT |
| SR-APT-005 | SH-006 | appointments/views.py | Appointment, Doctor | My Patients | SI, UI |
| SR-APT-006 | SH-004, SH-005 | appointments/services.py | Appointment.status | Assignment list | AT |
| SR-APT-007 | SH-005, SH-007 | appointments/services.py | Appointment.status | Assignment workflow | AT |
| SR-APT-008 | SH-005 | appointments/services.py | Appointment | Assignment form | AT |

### 3.5 Clinical Consultation

| SRS ID | Stakeholder ID | Implementation | Database | Interface | Verification |
|---|---|---|---|---|---|
| SR-CLN-001 | SH-006, SH-014 | encounters/views.py, services.py | Appointment, Doctor | Consultation form | AT |
| SR-CLN-002 | SH-007 | encounters/forms.py, services.py | Encounter | Consultation form | SI, RV |
| SR-CLN-003 | SH-007 | encounters/forms.py, models.py | Encounter.notes | Consultation form | SI, UI |
| SR-CLN-004 | SH-007 | encounters/services.py, prescriptions/models.py | Prescription | Consultation form | AT, UI |
| SR-CLN-005 | SH-007 | encounters/models.py, services.py | Encounter.appointment_id | Consultation workflow | AT, DB |
| SR-CLN-006 | SH-012 | encounters/services.py | Appointment.completed_at | Consultation workflow | AT, SI |
| SR-CLN-007 | SH-007, SH-008 | encounters/models.py | Encounter, Appointment | Clinical history | SI, RV |
| SR-CLN-008 | SH-008 | encounters/views.py | Encounter, Doctor | Clinical history | SI, UI, RV |
| SR-CLN-009 | SH-007, SH-009 | encounters/services.py | Appointment, Encounter, Prescription, Bill | Consultation workflow | AT |

### 3.6 Billing and Payment

| SRS ID | Stakeholder ID | Implementation | Database | Interface | Verification |
|---|---|---|---|---|---|
| SR-BIL-001 | SH-009 | encounters/services.py | Bill | Billing list | AT, UI |
| SR-BIL-002 | SH-009 | encounters/services.py | Doctor, Bill | Billing list | AT |
| SR-BIL-003 | SH-009 | billing/models.py | Bill.status | Billing list | AT, SI |
| SR-BIL-004 | SH-010 | billing/views.py, services.py | Bill | Payment action | AT, UI |
| SR-BIL-005 | SH-010 | billing/services.py | Bill.status | Payment action | AT |
| SR-BIL-006 | SH-010, SH-016 | billing/services.py | Bill.paid_at, paid_by | Billing list | AT, SI |
| SR-BIL-007 | SH-009 | billing/models.py | Bill.amount | Billing workflow | DB |
| SR-BIL-008 | SH-009, SH-010 | billing/models.py | Bill payment constraint | Billing workflow | DB, AT |

### 3.7 Reliability and Recovery

| SRS ID | Stakeholder ID | Implementation | Database or Storage | Interface | Verification |
|---|---|---|---|---|---|
| SR-REL-001 | SH-016 | reliability/services.py | AuditLog | Reliability dashboard | AT, UI |
| SR-REL-002 | SH-011 | reliability/services.py | ReliabilityEvent | Reliability dashboard | SI, UI |
| SR-REL-003 | SH-014 | reliability/views.py | User, Group | Reliability dashboard | AT |
| SR-REL-004 | SH-015 | reliability/views.py, recovery.py | Backup files | Create backup | AT, UI |
| SR-REL-005 | SH-015 | reliability/recovery.py | SQLite backup | Backup workflow | AT, RE |
| SR-REL-006 | SH-015 | reliability/recovery.py | SQLite foreign keys | Backup workflow | SI, RE |
| SR-REL-007 | SH-015 | reliability/management/commands/restore_backup.py | SQLite database | CLI | RE |
| SR-REL-008 | SH-015 | reliability/management/commands/restore_backup.py | Backup files | CLI | SI, RV |
| SR-REL-009 | SH-015 | reliability/management/commands/restore_backup.py | Safety backup | CLI | RE |
| SR-REL-010 | SH-016 | reliability/management/commands/restore_backup.py | AuditLog | CLI, dashboard | RE |
| SR-REL-011 | SH-012 | reliability/metrics.py | Appointment timestamps | Reliability dashboard | SI, UI |
| SR-REL-012 | SH-012 | reliability/metrics.py | Bill timestamps | Reliability dashboard | SI, UI |
| SR-REL-013 | SH-012 | reliability/metrics.py | Appointment, Bill | Reliability dashboard | SI, UI |
| SR-REL-014 | SH-012, SH-013 | reliability/metrics.py | Operational timestamps | Reliability dashboard | AT, UI |

## 4. Non-Functional Requirements Traceability

| SRS ID | Stakeholder ID | Implementation | Verification | Quality Attribute |
|---|---|---|---|---|
| NFR-001 | SH-001 | Patient database uniqueness | AT, CT, DB | Reliability |
| NFR-002 | SH-005 | Conditional appointment uniqueness | CT, DB | Reliability |
| NFR-003 | SH-007, SH-010 | Atomic clinical and payment services | AT | Integrity |
| NFR-004 | SH-014 | Role decorators and service authorization | AT | Security |
| NFR-005 | SH-014 | Django authentication framework | SI | Security |
| NFR-006 | SH-014 | CSRF middleware and template tokens | SI, RV | Security |
| NFR-007 | SH-014 | config/settings.py session configuration | SI, RV | Security |
| NFR-008 | SH-015 | SQLite backup and restoration | RE | Recoverability |
| NFR-009 | SH-016 | AuditLog and audit services | AT, SI | Auditability |
| NFR-010 | SH-013 | Modular Django application structure | SI | Maintainability |
| NFR-011 | SH-001, SH-014 | Synthetic academic demonstration data | RV | Privacy |
| NFR-012 | SH-011, SH-015 | Django automated test suite | AT, CT | Testability |
| NFR-013 | SH-002, SH-003 | Forms and validation feedback | UI | Usability |
| NFR-014 | SH-015 | requirements.txt and README.md | SI, RV | Portability |

## 5. Stakeholder Coverage

| Stakeholder Requirement | Representative Software Requirements |
|---|---|
| SH-001 | SR-PAT-001, SR-PAT-007, SR-PAT-008 |
| SH-002 | SR-PAT-002, SR-PAT-003 |
| SH-003 | SR-PAT-004, SR-PAT-005, SR-PAT-006 |
| SH-004 | SR-DOC-005, SR-APT-001, SR-APT-004 |
| SH-005 | SR-APT-003, SR-APT-007, NFR-002 |
| SH-006 | SR-APT-005, SR-CLN-001 |
| SH-007 | SR-CLN-002, SR-CLN-005, SR-CLN-009 |
| SH-008 | SR-CLN-007, SR-CLN-008 |
| SH-009 | SR-BIL-001, SR-BIL-002, SR-BIL-007 |
| SH-010 | SR-BIL-004, SR-BIL-005, SR-BIL-008 |
| SH-011 | SR-REL-002, NFR-012 |
| SH-012 | SR-REL-011, SR-REL-012, SR-REL-013 |
| SH-013 | SR-REL-014, NFR-010 |
| SH-014 | SR-AUT-002, SR-AUT-003, NFR-004 |
| SH-015 | SR-REL-004, SR-REL-007, NFR-008 |
| SH-016 | SR-REL-001, SR-REL-010, NFR-009 |

## 6. Recorded Verification Evidence

| Evidence ID | Verification Area | Recorded Result |
|---|---|---|
| EV-001 | Accounts tests | 7 tests passed |
| EV-002 | Patient tests | 12 tests passed |
| EV-003 | Assignment tests | 9 tests passed |
| EV-004 | Clinical and payment tests | 10 tests passed |
| EV-005 | Reliability tests | 15 tests passed |
| EV-006 | Concurrency tests | 2 tests passed |
| EV-007 | Concurrent exact duplicate registration | One record created |
| EV-008 | Concurrent duplicate assignment | One assignment created |
| EV-009 | Backup integrity verification | Passed |
| EV-010 | Isolated patient data recovery | 2 of 2 records recovered |
| EV-011 | Restore management command | Passed |
| EV-012 | Restore audit verification | One restoration audit record |
| EV-013 | Original operational database preservation | Unchanged during isolated recovery |

Recorded verification date: 15 December 2026.

The test results above represent previously executed
verification activities.

They do not establish individual automated coverage
for every requirement in this document.

## 7. Quality Objective Traceability

| Reliability Objective | Requirements | Control |
|---|---|---|
| Prevent duplicate identity | SR-PAT-007, SR-PAT-008, NFR-001 | Validation and uniqueness |
| Prevent assignment conflict | SR-APT-003, NFR-002 | Conditional uniqueness |
| Prevent unauthorized access | SR-AUT-003, SR-CLN-001 | RBAC and ownership |
| Prevent incomplete transactions | SR-CLN-009, NFR-003 | Atomic transactions |
| Prevent duplicate payment | SR-BIL-005 | Conditional state update |
| Preserve financial integrity | SR-BIL-007, SR-BIL-008 | Check constraints |
| Support accountability | SR-REL-001, NFR-009 | Audit logging |
| Support recovery | SR-REL-004 to SR-REL-010 | Verified backup and restore |
| Measure process performance | SR-REL-011 to SR-REL-014 | Timestamp-derived KPIs |

## 8. Traceability Coverage

| Requirement Category | Defined | Mapped |
|---|---|---|
| Stakeholder requirements | 16 | 16 |
| Functional requirements | 60 | 60 |
| Non-functional requirements | 14 | 14 |
| Total software requirements | 74 | 74 |

Requirement mapping coverage:

Mapped software requirements / Defined software requirements

74 / 74 x 100 = 100 percent

This is documentation traceability coverage.

It is not automated test coverage, code coverage or
proof of complete requirement satisfaction.

## 9. Verification Gaps

The following areas require additional evidence or
dedicated verification:

- Exact test-method mapping for every requirement.
- Session expiration behavior.
- CSRF rejection through browser-level testing.
- Complete clinical history access scenarios.
- Explicit protected deletion test cases.
- Fresh-environment installation verification.
- Concurrent near-duplicate patient registration.
- Recovery when the current database is corrupted.
- Production security and scalability.
- Synthetic dataset review.
- Independent verification of each KPI formula.

## 10. Change Management

When a requirement changes:

1. Update the stakeholder requirement if applicable.
2. Update the SRS.
3. Update the traceability matrix.
4. Modify affected implementation modules.
5. Update database migrations if required.
6. Update affected interfaces and process diagrams.
7. Update test cases.
8. Execute regression tests.
9. Record verification evidence.
10. Commit the changes to version control.

## 11. Limitations

This RTM was prepared retrospectively using the
implemented academic prototype.

Verification classifications represent available or
planned verification methods.

No unsupported claim of complete automated requirement
coverage is made.

Deferred modules are not represented as implemented
requirements.


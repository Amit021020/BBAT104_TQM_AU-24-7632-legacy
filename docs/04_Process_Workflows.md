# Process Workflow Analysis

## Project Information

- Project: MediCare Hospital Management System
- Developer: Amit Suyal
- University: Amrapali University
- Course: BBAT104 - Total Quality Management
- Quality Objective: Q01 - Improve Reliability
- Version: 1.0

## 1. Purpose

This document describes the outpatient department
workflow, its potential failure points and the
reliability controls implemented in MediCare HMS.

The analysis compares a hypothetical manual hospital
workflow with the implemented digital workflow.

No actual hospital field study is claimed.

## 2. As-Is Process

### 2.1 Existing Process Scenario

1. Patient arrives at the hospital.
2. Receptionist searches existing manual records.
3. Patient information is recorded if required.
4. Receptionist identifies an available doctor.
5. Patient is assigned to the doctor.
6. Patient waits for consultation.
7. Doctor records symptoms and diagnosis.
8. Doctor prepares a prescription if required.
9. Billing staff calculates consultation charges.
10. Payment is collected and recorded.
11. Records are stored for future reference.

### 2.2 Potential Process Problems

| ID | Process | Potential Failure | Effect |
|---|---|---|---|
| PF-01 | Registration | Duplicate patient identity | Fragmented clinical history |
| PF-02 | Registration | Invalid demographic information | Incorrect patient records |
| PF-03 | Assignment | Duplicate active assignment | Queue inconsistency |
| PF-04 | Assignment | Unavailable doctor selected | Treatment delay |
| PF-05 | Consultation | Missing symptoms or diagnosis | Incomplete clinical record |
| PF-06 | Consultation | Unauthorized clinical access | Confidentiality risk |
| PF-07 | Billing | Incorrect consultation charge | Financial inconsistency |
| PF-08 | Payment | Duplicate payment recording | Incorrect financial records |
| PF-09 | Record storage | Accidental data loss | Loss of operational history |
| PF-10 | Monitoring | Missing operational timestamps | Inability to measure delays |
| PF-11 | Accountability | Missing activity records | Difficult failure investigation |
| PF-12 | Clinical completion | Partial record creation | Inconsistent clinical and billing data |

These failure modes are identified through academic
process analysis and are not measured hospital incidents.

## 3. To-Be Process

### 3.1 Digital OPD Workflow

1. Receptionist authenticates into the system.
2. Receptionist searches existing patient records.
3. Existing patient is selected if found.
4. Otherwise, patient information is entered.
5. Registration validation is performed.
6. A unique UHID is generated for a valid new patient.
7. Receptionist selects an active doctor.
8. System validates patient and doctor availability.
9. System checks for an existing waiting assignment.
10. A valid assignment enters CHECKED_IN status.
11. Assignment timestamp is recorded.
12. Doctor authenticates into the system.
13. Doctor views assigned patients.
14. Doctor selects a waiting patient.
15. Doctor enters symptoms and diagnosis.
16. Doctor optionally records medicines and notes.
17. System verifies ownership and consultation state.
18. Consultation completion executes atomically.
19. Encounter and optional prescription are created.
20. A pending consultation bill is generated.
21. Appointment status becomes COMPLETED.
22. Receptionist views the pending bill.
23. Receptionist records payment.
24. Bill status becomes PAID.
25. Payment timestamp and responsible user are recorded.
26. Administrator reviews reliability information.
27. Administrator creates verified backups as required.

## 4. Process Inputs and Outputs

| Process | Input | Output | Responsible Role |
|---|---|---|---|
| Authentication | Username and password | Authenticated session | All roles |
| Patient search | Search information | Matching patient records | Receptionist |
| Registration | Patient demographics | Patient record and UHID | Receptionist |
| Assignment | Patient, doctor and reason | Waiting appointment | Receptionist |
| Consultation | Symptoms and diagnosis | Clinical encounter | Doctor |
| Prescription | Medicines and instructions | Optional prescription | Doctor |
| Billing | Doctor consultation fee | Pending bill | System |
| Payment | Pending bill | Paid bill | Receptionist |
| Monitoring | Operational records | KPI and audit dashboard | Administrator |
| Backup | Current database | Verified backup file | Administrator |
| Restoration | Valid backup | Restored database | Technical operator |

## 5. Role-Based Responsibilities

### 5.1 Receptionist

- Authenticate using an authorized account.
- Search existing patient records.
- Register new patients.
- Update authorized patient information.
- Assign patients to active doctors.
- Cancel eligible waiting assignments.
- View consultation bills.
- Record payments.

### 5.2 Doctor

- Authenticate using an authorized account.
- View assigned patients.
- Review permitted clinical history.
- Record symptoms and diagnosis.
- Record optional medicines and instructions.
- Complete consultation.

### 5.3 Administrator

- View operational information.
- Review reliability indicators.
- Inspect audit and failure records.
- Create verified database backups.

### 5.4 Technical Operator

- Maintain technical configuration.
- Manage accounts through authorized administration.
- Perform offline database restoration.
- Verify recovered information.

### 5.5 Patient

The patient provides demographic and clinical information
and receives treatment through hospital staff.

A separate patient portal is not implemented.

## 6. Decision Points and Exception Handling

| Decision | Valid Outcome | Invalid Outcome |
|---|---|---|
| Are credentials valid? | Create session | Reject authentication |
| Does user have required role? | Continue operation | Deny access |
| Does patient already exist? | Select existing patient | Register if appropriate |
| Is registration information valid? | Save patient | Display validation error |
| Is a potential duplicate detected? | Review existing record | Reject duplicate registration |
| Are patient and doctor active? | Continue assignment | Reject assignment |
| Does patient already have a waiting assignment? | Reject new assignment | Continue if none exists |
| Is doctor authorized for this patient? | Continue consultation | Deny access |
| Are symptoms and diagnosis provided? | Complete consultation | Reject incomplete form |
| Is appointment waiting? | Complete consultation | Reject invalid transition |
| Does clinical transaction succeed? | Commit changes | Roll back changes |
| Is bill pending? | Record payment | Reject repeated payment |
| Does backup pass integrity checks? | Retain verified backup | Report backup failure |
| Is restoration confirmed offline? | Continue recovery checks | Reject restoration |

## 7. Appointment State Management

### Supported Operational States

- CHECKED_IN: Patient is waiting.
- COMPLETED: Consultation is complete.
- CANCELLED: Assignment is cancelled.

BOOKED is retained as a historical compatibility state.

### State Transition Rules

| Current State | Requested State | Result |
|---|---|---|
| New assignment | CHECKED_IN | Allowed |
| CHECKED_IN | COMPLETED | Allowed for assigned doctor |
| CHECKED_IN | CANCELLED | Allowed for receptionist |
| BOOKED | CANCELLED | Allowed for eligible legacy record |
| COMPLETED | COMPLETED | Rejected |
| COMPLETED | CHECKED_IN | Rejected |
| CANCELLED | COMPLETED | Rejected |
| CANCELLED | CHECKED_IN | Rejected |

A cancelled assignment may be followed by a new
assignment record.

The existing cancelled record is preserved.

## 8. Billing State Management

| Current State | Requested State | Result |
|---|---|---|
| New bill | PENDING | Automatic creation |
| PENDING | PAID | Authorized payment recording |
| PAID | PAID | Rejected |
| PAID | PENDING | Not supported |

Payment recording is an internal administrative action.

No external payment processing or refund workflow
is implemented.

## 9. Error Prevention and Poka-Yoke

Poka-Yoke refers to mistake-proofing mechanisms
that prevent or detect errors before they propagate.

| Control ID | Failure | Implemented Control |
|---|---|---|
| PC-01 | Duplicate patient identity | UHID and unique identity constraint |
| PC-02 | Potential duplicate identity | Normalized name and matching details |
| PC-03 | Invalid phone number | Ten-digit validation |
| PC-04 | Future birth date | Date validation |
| PC-05 | Duplicate waiting assignment | Conditional database uniqueness |
| PC-06 | Inactive patient or doctor | Availability validation |
| PC-07 | Unauthorized operation | Backend role checks |
| PC-08 | Unauthorized consultation | Assigned doctor ownership check |
| PC-09 | Incomplete consultation | Required clinical fields |
| PC-10 | Partial clinical transaction | Atomic transaction and rollback |
| PC-11 | Duplicate encounter | One-to-one database relationship |
| PC-12 | Duplicate payment | Conditional payment state update |
| PC-13 | Negative charge | Database check constraint |
| PC-14 | Accidental data loss | Verified backup and restoration |
| PC-15 | Missing accountability | Audit logging |

## 10. As-Is and To-Be Comparison

| Area | As-Is Scenario | To-Be Implementation |
|---|---|---|
| Patient identity | Manual identification | Unique internal UHID |
| Duplicate prevention | Staff-dependent checking | Validation and constraints |
| Assignment | Manual coordination | Controlled digital assignment |
| Waiting queue | Manual tracking | Timestamped waiting records |
| Consultation | Paper documentation | Structured encounter workflow |
| Prescription | Paper prescription | Stored prescription text |
| Billing | Manual calculation | Doctor fee-based bill creation |
| Payment | Manual entry | Controlled payment transition |
| Authorization | Staff-dependent controls | Backend role authorization |
| Accountability | Manual records | Supported audit logging |
| Recovery | Manual copies | Verified SQLite backups |
| Monitoring | Manual measurement | Timestamp-derived KPIs |

## 11. Process Performance Indicators

### KPI-001: Clinical Turnaround Time

Consultation completion time minus assignment time.

Measures the combined waiting and consultation interval.

### KPI-002: Billing Turnaround Time

Payment time minus bill creation time.

Measures the interval between bill generation and
payment recording.

### KPI-003: Total Visit Duration

Payment time minus assignment time.

Measures the recorded OPD visit interval.

All indicators are calculated in minutes.

Missing or invalid timestamp observations are excluded
from the relevant averages.

No measured As-Is baseline or percentage improvement
is claimed.

## 12. TQM Alignment

The implemented workflow supports:

- Process standardization.
- Error prevention.
- Data integrity.
- Operational accountability.
- Performance measurement.
- Failure investigation.
- Corrective and preventive action.
- Continuous improvement through PDCA.

The system demonstrates reliability controls in
an academic environment rather than certified
hospital operational performance.

## 13. Scope Limitations

- Direct walk-in assignment replaces future scheduling.
- No separate consultation-start timestamp is recorded.
- Waiting time cannot be isolated from consultation time.
- No dedicated laboratory workflow.
- No separate nursing or pharmacy workflow.
- No patient self-service portal.
- No external payment gateway.
- No complete hospital-wide patient timeline.
- No real-world hospital process measurements.

## 14. Related Diagrams

- diagrams/As_Is_Process.md
- diagrams/To_Be_Process.md
- diagrams/Architecture.md
- diagrams/ER_Diagram.md


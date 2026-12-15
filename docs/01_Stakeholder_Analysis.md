# Stakeholder Analysis

## Project Information

- Project: MediCare Hospital Management System
- Developer: Amit Suyal
- University: Amrapali University
- Course: BBAT104 - Total Quality Management
- Quality Objective: Q01 - Improve Reliability
- Version: 1.0

## 1. Problem Statement

Manual and poorly integrated hospital processes can result
in duplicate patient records, incorrect patient assignments,
incomplete clinical documentation, billing errors,
unauthorized access and accidental data loss.

MediCare HMS addresses these risks through a connected
digital OPD workflow with preventive reliability controls.

These problems represent the academic problem scenario,
not findings from an actual hospital field study.

## 2. Stakeholder Register

| ID | Stakeholder | Need | System Interaction | Success Measure |
|---|---|---|---|---|
| ST-01 | Patient | Accurate identification and timely treatment | Assisted through reception | Duplicate prevention and visit duration |
| ST-02 | Receptionist | Reliable registration and assignment | Patient and appointment modules | Valid registration and assignment |
| ST-03 | Doctor | Accurate clinical context | Consultation and history | Complete clinical records |
| ST-04 | Billing staff | Correct charges and payment records | Receptionist billing interface | Duplicate payment prevention |
| ST-05 | Quality manager | Evidence of reliability | Administrator reliability dashboard | KPI and incident visibility |
| ST-06 | Hospital manager | Operational visibility | Administrator dashboard | Completed visits and payments |
| ST-07 | IT administrator | Secure and recoverable system | Django admin and recovery tools | Backup and recovery verification |

## 3. Stakeholder Requirements

| ID | Stakeholder | Requirement |
|---|---|---|
| SH-001 | Patient | Patient identity shall remain unique and consistent. |
| SH-002 | Receptionist | Existing patient records shall be searchable. |
| SH-003 | Receptionist | Invalid registration data shall be rejected. |
| SH-004 | Receptionist | Patients shall be assigned to active doctors. |
| SH-005 | Receptionist | Duplicate active assignments shall be prevented. |
| SH-006 | Doctor | Doctors shall access their assigned patients. |
| SH-007 | Doctor | Clinical information shall be recorded reliably. |
| SH-008 | Doctor | Relevant previous consultation history shall be accessible. |
| SH-009 | Billing staff | Consultation charges shall be generated consistently. |
| SH-010 | Billing staff | Duplicate payments shall be prevented. |
| SH-011 | Quality manager | Important operational failures shall be traceable. |
| SH-012 | Quality manager | Process turnaround indicators shall be measurable. |
| SH-013 | Hospital manager | Operational information shall be available. |
| SH-014 | IT administrator | Unauthorized operations shall be prevented. |
| SH-015 | IT administrator | Hospital data shall be recoverable from verified backups. |
| SH-016 | IT administrator | Important operations shall be auditable. |

## 4. Stakeholder Prioritisation

### Primary Stakeholders

- Patient
- Receptionist
- Doctor
- Hospital administrator

### Supporting Stakeholders

- Billing staff
- Quality manager
- Hospital manager
- IT administrator

## 5. Role Consolidation

The academic prototype uses three operational roles:

1. Administrator
2. Receptionist
3. Doctor

Billing responsibilities are assigned to the receptionist.

Quality monitoring and operational oversight are assigned
to the administrator.

Technical configuration is managed using Django superuser
accounts and offline management commands.

Patients interact with the system through hospital staff.
A separate patient portal is outside the current scope.

## 6. Stakeholder Validation

Stakeholder requirements are derived from the academic
project guidelines and the selected OPD workflow.

No actual hospital interviews or stakeholder surveys
are claimed.

Validation is performed through application demonstrations,
automated tests and recovery experiments.


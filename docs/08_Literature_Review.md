# Literature Review and Existing System Benchmarking

## Project Information

- Project: MediCare Hospital Management System
- Developer: Amit Suyal
- University: Amrapali University
- Course: BBAT104 - Total Quality Management
- Quality Objective: Q01 - Improve Reliability
- Version: 1.0
- Reference access date: 15 December 2026

## 1. Introduction

Hospital Management Systems support the coordination
of clinical, administrative and financial processes.

Reliable information management is important because
incorrect patient identification, incomplete clinical
records, unauthorized access and inconsistent billing
can disrupt hospital operations.

This literature review examines healthcare quality
frameworks, digital health initiatives and existing
healthcare information systems.

The findings inform the design and reliability
objectives of MediCare HMS.

## 2. Research Objectives

- Understand healthcare information management.
- Identify relevant healthcare quality principles.
- Study digital patient identification.
- Examine established healthcare software systems.
- Identify suitable reliability controls.
- Justify the scope of the academic prototype.
- Identify limitations and future improvements.

## 3. Research Methodology

The review uses secondary research based on:

- Official healthcare accreditation resources.
- Government digital health documentation.
- Official hospital software documentation.
- Published healthcare platform feature descriptions.
- Academic comparison with the implemented prototype.

No hospital interviews, field surveys, commercial
system penetration tests or direct operational
performance measurements were conducted.

The comparison is qualitative and feature-based.

## 4. Hospital Information Management

Hospital information systems support coordination
between registration, clinical care, billing and
administrative functions.

Important design considerations include:

- Consistent patient identification.
- Accurate and retrievable clinical information.
- Controlled access to sensitive records.
- Reliable workflow transitions.
- Consistent financial information.
- Operational accountability.
- Recovery from data loss.
- Performance measurement.

These considerations inform the reliability-focused
design of MediCare HMS.

## 5. NABH Healthcare Quality Framework

### 5.1 Overview

The National Accreditation Board for Hospitals and
Healthcare Providers is a constituent board of the
Quality Council of India.

Its hospital accreditation framework addresses
healthcare quality and patient safety [R1].

### 5.2 Relevant Quality Areas

The following areas are relevant to this project:

- Access and continuity of care.
- Patient safety and quality improvement.
- Medication management.
- Information management.
- Management responsibilities.

The sixth-edition hospital standards discuss the
accuracy, security, availability and confidentiality
of healthcare information [R2].

### 5.3 Application to MediCare HMS

| Quality Area | Project Implementation |
|---|---|
| Patient identification | Unique internal UHID |
| Information accuracy | Registration and clinical validation |
| Continuity of care | Preserved consultation records |
| Confidentiality | Backend role authorization |
| Information integrity | Database constraints and transactions |
| Accountability | Audit records |
| Information availability | Verified backup and restoration |
| Quality improvement | Reliability dashboard and KPIs |

### 5.4 Limitations

MediCare HMS addresses selected information-management
and reliability principles.

The application has not undergone NABH assessment.

No NABH accreditation, certification or complete
standards compliance is claimed.

## 6. Ayushman Bharat Digital Mission

### 6.1 Overview

The Ayushman Bharat Digital Mission is an Indian
digital health initiative managed by the National
Health Authority.

Its framework supports interoperable digital health
information and consent-based record exchange [R3].

### 6.2 Patient Identification

ABDM documentation describes voluntary ABHA
participation and recognizes provider-specific
patient identifiers.

A healthcare provider can retain its internal
patient identifier while supporting optional
ABHA linkage where implemented [R3].

### 6.3 Application to MediCare HMS

MediCare HMS uses an internally generated UHID.

The identifier is generated independently of:

- Aadhaar.
- ABHA.
- External identity providers.

Patient registration does not require a national
identity number.

Only synthetic patient information should be used
for academic demonstration.

### 6.4 Interoperability Limitations

The following capabilities are outside the
current implementation:

- ABHA creation and verification.
- ABDM API integration.
- Consent-based external health record exchange.
- Health Information Provider integration.
- Health Information User integration.
- Standardized external clinical record exchange.

The application is not ABDM certified.

## 7. Existing System Study: Bahmni

### 7.1 Overview

Bahmni is an open-source hospital information
management solution supporting clinical and
administrative workflows.

Its documentation describes healthcare facility
implementations in India and other countries [R4].

### 7.2 Functional Capabilities

Published Bahmni features include:

- Patient registration and identification.
- Clinical record management.
- Prescription and investigation workflows.
- Laboratory management.
- Inpatient and bed management.
- Billing and accounting.
- Inventory management.
- Operational reporting [R5].

### 7.3 Registration Workflow

Bahmni supports front-desk registration, patient
search and configurable demographic information.

Its registration workflow can also support
visit-related coordination [R6].

### 7.4 Billing Workflow

Bahmni integrates financial operations through
its accounting subsystem.

Published capabilities include product-based
billing, financial records, payment handling
and accounting reports [R7].

### 7.5 Relevance to MediCare HMS

Bahmni provides a reference for organizing
hospital processes into functional modules.

MediCare HMS adopts a narrower academic scope:

- Patient registration.
- Doctor assignment.
- Clinical consultation.
- Basic prescription storage.
- Consultation billing.
- Reliability monitoring.
- Database recovery.

The original repository was derived from Bahmni
Docker. The current application is a separate
Django-based academic redevelopment.

Original attribution and licensing notices are
retained in the project repository.

MediCare HMS does not claim to reproduce the
complete Bahmni architecture or feature set.

## 8. Existing System Study: Apollo 24/7

### 8.1 Overview

Apollo 24/7 is a digital healthcare platform
associated with Apollo's healthcare ecosystem.

It provides patient-facing access to healthcare
services through digital interfaces [R8].

### 8.2 Published Functional Capabilities

- Doctor discovery and appointment booking.
- Remote medical consultations.
- Diagnostic services.
- Online pharmacy services.
- Personal medical record access.
- Digital payment workflows [R8, R9].

### 8.3 Relevance to MediCare HMS

Apollo 24/7 demonstrates the importance of
coordinating patient access, consultations,
payments and health information.

MediCare HMS implements a staff-operated
outpatient workflow rather than a patient-facing
commercial healthcare platform.

### 8.4 Benchmarking Limitations

The review examines publicly documented features.

Apollo's internal database schema, transaction
mechanisms, backup infrastructure and operational
reliability measurements were not examined.

No unsupported conclusions about its internal
hospital information systems are made.

## 9. Comparative Feature Analysis

| Feature | Bahmni | Apollo 24/7 | MediCare HMS |
|---|---|---|---|
| Patient registration | Available | Patient-facing | Implemented |
| Patient identification | Available | Account-based | Internal UHID |
| Patient search | Available | Not assessed | Implemented |
| Doctor coordination | Configurable | Doctor selection | Direct assignment |
| Future scheduling | Not assessed | Available | Deferred |
| Clinical documentation | Available | Consultation records | Implemented |
| Prescription management | Available | Available | Basic text storage |
| Billing | Comprehensive | Digital payments | Consultation billing |
| Laboratory | Available | Diagnostic services | Not implemented |
| Pharmacy | Available | Available | Not implemented |
| Inpatient management | Available | Not assessed | Not implemented |
| Inventory | Available | Not assessed | Not implemented |
| Patient portal | Not assessed | Available | Not implemented |
| Duplicate prevention | Not assessed | Not assessed | Implemented |
| Audit logging | Not assessed | Not assessed | Implemented |
| Database recovery | Not assessed | Not assessed | Locally verified |
| Operational reporting | Available | Not assessed | Basic dashboard |
| Reliability KPIs | Not assessed | Not assessed | Three process KPIs |

Not assessed means that the reviewed sources do
not establish sufficient implementation details.

It does not indicate that a feature is absent.

The comparison does not rank overall software
quality or establish performance superiority.

## 10. Identified Academic Design Needs

The reviewed frameworks and systems highlight
several relevant design needs.

| ID | Design Need | Proposed Academic Control |
|---|---|---|
| DN-01 | Consistent patient identity | Unique UHID |
| DN-02 | Duplicate record prevention | Validation and unique constraints |
| DN-03 | Controlled patient assignment | Conditional uniqueness |
| DN-04 | Complete clinical information | Required consultation fields |
| DN-05 | Authorized clinical access | Role and ownership checks |
| DN-06 | Consistent clinical completion | Atomic transactions |
| DN-07 | Accurate financial records | Controlled billing state |
| DN-08 | Operational accountability | Audit logging |
| DN-09 | Recoverable information | Verified SQLite backups |
| DN-10 | Measurable process performance | Timestamp-derived KPIs |

These are design needs for the academic prototype.

They are not claims that existing commercial
or open-source systems lack these capabilities.

## 11. Research-to-Requirement Mapping

| Reference Area | Relevant SRS Requirements |
|---|---|
| Patient identity | SR-PAT-001, SR-PAT-007, SR-PAT-008 |
| Registration accuracy | SR-PAT-004, SR-PAT-005, SR-PAT-006 |
| Information confidentiality | SR-AUT-003, SR-CLN-001 |
| Clinical documentation | SR-CLN-002, SR-CLN-007 |
| Workflow consistency | SR-APT-003, SR-CLN-009 |
| Financial integrity | SR-BIL-005, SR-BIL-007, SR-BIL-008 |
| Accountability | SR-REL-001, NFR-009 |
| Information recovery | SR-REL-004 to SR-REL-010 |
| Quality measurement | SR-REL-011 to SR-REL-014 |

## 12. Total Quality Management Application

### 12.1 Process Standardization

The system establishes a defined sequence from
patient registration to consultation and payment.

### 12.2 Poka-Yoke

Validation, uniqueness constraints and controlled
state transitions act as mistake-proofing controls.

### 12.3 Failure Mode and Effects Analysis

FMEA is used to identify potential process failures,
their consequences and suitable preventive controls.

### 12.4 Root Cause Analysis

RCA is used to investigate observed defects and
potential causes of operational failures.

### 12.5 Corrective and Preventive Action

CAPA documents corrective measures and preventive
controls intended to reduce recurrence.

### 12.6 Plan-Do-Check-Act

PDCA provides a structured approach to planning,
implementing, verifying and improving controls.

### 12.7 Process Measurement

Operational timestamps support measurement of
clinical turnaround, billing turnaround and
total recorded visit duration.

## 13. Project Contribution

MediCare HMS demonstrates how reliability
engineering and TQM principles can be applied
to a limited outpatient management system.

The principal academic contribution is the
implementation and verification of selected
software reliability controls.

Previously recorded verification includes:

- 55 passing automated tests.
- Concurrent duplicate registration verification.
- Concurrent duplicate assignment verification.
- Transaction rollback verification.
- Unauthorized operation rejection.
- Duplicate payment prevention.
- Backup integrity verification.
- Isolated database restoration verification.

These results relate to the academic prototype.

They do not establish clinical effectiveness,
production availability or comparative superiority
over established healthcare systems.

## 14. Research Limitations

- Secondary research only.
- No direct hospital field observations.
- No commercial system source-code inspection.
- No comparative load testing.
- No measured hospital performance baseline.
- No verified reduction in clinical error rates.
- No formal healthcare accreditation assessment.
- No ABDM certification assessment.
- Limited academic implementation scope.

The reviewed product documentation describes
published capabilities and is not independent
verification of every product claim.

## 15. Conclusion

The reviewed healthcare frameworks emphasize
accurate information, controlled access,
continuity of care and quality management.

Existing healthcare platforms demonstrate the
value of coordinating administrative and
clinical processes digitally.

MediCare HMS applies selected principles through
a modular outpatient workflow with explicit
reliability controls and verification evidence.

The project is intended for academic demonstration
and continuous improvement rather than production
hospital deployment.

## 16. References

[R1] National Accreditation Board for Hospitals and
Healthcare Providers. Hospital Accreditation Programme.
https://portal.nabh.co/Hospitals.aspx

[R2] National Accreditation Board for Hospitals and
Healthcare Providers. Hospital Accreditation Standards,
Sixth Edition, January 2025. Chapter 10:
Information Management System.
https://testing.nabh.co/wp-content/uploads/2025/07/NABH-Hospital-Accreditation-Standard-6th-Edition-January-2025.pdf

[R3] National Health Authority. Ayushman Bharat
Digital Mission. HIP and HIU Guidelines.
https://abdm.gov.in/strapicms/uploads/HIP_HIU_Guidelines_f85df336ec.pdf

[R4] Bahmni. Implementation Scenarios and Factors
to Consider.
https://bahmni.atlassian.net/wiki/spaces/BAH/pages/69304335

[R5] Bahmni. Feature List.
https://www.bahmni.org/feature-list

[R6] Bahmni. Patient Registration.
https://www.bahmni.org/registration

[R7] Bahmni. Billing and Accounting.
https://www.bahmni.org/billing-and-accounting

[R8] Apollo 24/7. About Us.
https://www.apollo247.com/AboutUs

[R9] Apollo 24/7. Frequently Asked Questions.
https://www.apollo247.com/faq

All online references accessed on 15 December 2026.


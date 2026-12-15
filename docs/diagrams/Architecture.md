# MediCare HMS Architecture Diagrams

## 1. Logical System Architecture

```mermaid
flowchart TD

    subgraph Users["User Layer"]
        A[Administrator]
        R[Receptionist]
        D[Doctor]
    end

    subgraph Presentation["Presentation Layer"]
        B[Web Browser]
        T[HTML CSS Django Templates]
    end

    subgraph Security["Request and Security Layer"]
        U[URL Routing]
        M[Django Middleware]
        AUTH[Authentication and RBAC]
        V[Django Views and Forms]
    end

    subgraph Application["Application Layer"]
        AC[Accounts]
        P[Patients]
        DOC[Doctors]
        AP[Appointments]
        E[Encounters]
        PR[Prescriptions]
        BI[Billing]
        REL[Reliability]
    end

    subgraph Logic["Business Logic and Reliability Controls"]
        VAL[Input Validation]
        TX[Atomic Transactions]
        ST[State Transition Control]
        AUD[Audit and Reliability Events]
    end

    subgraph Persistence["Persistence Layer"]
        ORM[Django ORM]
        DB[(SQLite Database)]
    end

    subgraph Recovery["Recovery Layer"]
        BK[SQLite Backup Utility]
        CHECK[Integrity Verification]
        FILE[(Local Backup Files)]
        RESTORE[Offline Restore Command]
    end

    A --> B
    R --> B
    D --> B

    B <--> T
    T <--> U
    U --> M
    M --> AUTH
    AUTH --> V

    V --> AC
    V --> P
    V --> DOC
    V --> AP
    V --> E
    V --> BI
    V --> REL

    E --> PR
    E --> BI

    P --> VAL
    AP --> VAL
    AP --> ST
    E --> TX
    BI --> TX

    TX --> AUD
    REL --> AUD

    AC --> ORM
    DOC --> ORM
    VAL --> ORM
    ST --> ORM
    TX --> ORM
    AUD --> ORM

    ORM <--> DB

    REL --> BK
    DB --> BK
    BK --> CHECK
    CHECK --> FILE

    FILE --> RESTORE
    RESTORE --> DB
```

This diagram represents logical responsibilities.
Not every request passes through every reliability
component.

## 2. Consultation Sequence Diagram

```mermaid
sequenceDiagram

    actor Doctor
    participant Browser
    participant View as Django View
    participant Service as Consultation Service
    participant DB as SQLite Database

    Doctor->>Browser: Submit consultation
    Browser->>View: POST consultation data
    View->>View: Authenticate and validate role
    View->>View: Validate submitted form

    alt Invalid request
        View-->>Browser: Reject request
    else Valid request
        View->>Service: Complete consultation
        Service->>Service: Verify assigned doctor

        Service->>DB: Begin atomic transaction
        Service->>DB: Update waiting appointment
        Service->>DB: Create encounter

        opt Medicines supplied
            Service->>DB: Create prescription
        end

        Service->>DB: Create pending bill
        Service->>DB: Record audit action

        alt All operations succeed
            Service->>DB: Commit transaction
            Service-->>View: Success
            View-->>Browser: Success response
        else Transaction failure
            Service->>DB: Rollback transaction
            Service-->>View: Operation failed
            View-->>Browser: Error response
        end
    end
```

## 3. Deployment Architecture

```mermaid
flowchart TD

    USER[Hospital Staff]

    subgraph Local["Local Linux Workstation"]

        BROWSER[Web Browser]

        subgraph Python["Python Virtual Environment"]
            SERVER[Django Development Server]
            APP[MediCare HMS Applications]
            ORM[Django ORM]
        end

        DB[(db.sqlite3)]
        BACKUPS[(Local Backup Directory)]
        SOURCE[Git Working Repository]
    end

    GITHUB[GitHub Repository]

    USER --> BROWSER
    BROWSER <-->|Local HTTP| SERVER
    SERVER --> APP
    APP --> ORM
    ORM <--> DB

    DB -->|SQLite Backup API| BACKUPS
    BACKUPS -->|Offline Restore| DB

    SOURCE <-->|Git Push and Pull| GITHUB
```

GitHub stores project source code and documentation.

The operational database, secrets and backup files
are excluded from Git tracking.

## 4. Architecture Classification

- Modular monolithic architecture.
- Django Model-View-Template pattern.
- Layered logical organization.
- Server-rendered web application.
- Single relational database.
- Local academic deployment.


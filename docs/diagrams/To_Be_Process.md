# To-Be OPD Process

## 1. Digital OPD Workflow

```mermaid
flowchart TD

    START([Patient arrives])
    LOGIN[Receptionist login]
    AUTH{Authorized?}
    SEARCH[Search patient records]
    EXISTS{Existing patient?}
    REG[Enter registration information]
    VALID{Valid and non-duplicate?}
    UHID[Create patient and UHID]
    SELECT[Select existing patient]
    ASSIGN[Select doctor and visit reason]
    AVAILABLE{Patient and doctor active?}
    DUP{Existing waiting assignment?}
    QUEUE[Create CHECKED_IN appointment]
    DOC[Doctor views assigned patients]
    OWN{Assigned doctor authorized?}
    CLINICAL[Enter clinical information]
    COMPLETE{Required information valid?}
    TX[Execute atomic consultation transaction]
    SUCCESS{Transaction successful?}
    DONE[Completed appointment and pending bill]
    BILL[Receptionist views bill]
    PENDING{Bill pending?}
    PAY[Record payment]
    END([OPD visit completed])

    START --> LOGIN
    LOGIN --> AUTH
    AUTH -->|No| DENIED[Access denied]
    AUTH -->|Yes| SEARCH

    SEARCH --> EXISTS
    EXISTS -->|Yes| SELECT
    EXISTS -->|No| REG
    REG --> VALID
    VALID -->|No| ERROR1[Reject and review registration]
    ERROR1 --> SEARCH
    VALID -->|Yes| UHID

    UHID --> ASSIGN
    SELECT --> ASSIGN
    ASSIGN --> AVAILABLE

    AVAILABLE -->|No| ERROR2[Reject unavailable assignment]
    ERROR2 --> ASSIGN
    AVAILABLE -->|Yes| DUP

    DUP -->|Yes| ERROR3[Reject duplicate assignment]
    DUP -->|No| QUEUE

    QUEUE --> DOC
    DOC --> OWN
    OWN -->|No| DENIED
    OWN -->|Yes| CLINICAL

    CLINICAL --> COMPLETE
    COMPLETE -->|No| ERROR4[Display validation error]
    ERROR4 --> CLINICAL
    COMPLETE -->|Yes| TX

    TX --> SUCCESS
    SUCCESS -->|No| ROLLBACK[Roll back transaction]
    SUCCESS -->|Yes| DONE

    DONE --> BILL
    BILL --> PENDING
    PENDING -->|No| ERROR5[Reject repeated payment]
    PENDING -->|Yes| PAY
    PAY --> END

    classDef control fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef failure fill:#fee2e2,stroke:#dc2626,color:#991b1b

    class AUTH,VALID,AVAILABLE,DUP,OWN,COMPLETE,TX,PENDING control
    class DENIED,ERROR1,ERROR2,ERROR3,ERROR4,ERROR5,ROLLBACK failure
```

## 2. Role-Based Swimlane Diagram

```mermaid
flowchart LR

    subgraph PAT["Patient"]
        P1([Arrives])
        P2[Provides information]
        P3[Receives consultation]
        P4[Provides payment]
        P5([Visit completed])
    end

    subgraph REC["Receptionist"]
        R1[Search or register patient]
        R2[Assign active doctor]
        R3[View pending bill]
        R4[Record payment]
    end

    subgraph SYS["MediCare HMS"]
        S1[Validate patient identity]
        S2[Validate assignment]
        S3[Create waiting record]
        S4[Validate consultation]
        S5[Atomic clinical completion]
        S6[Generate pending bill]
        S7[Update payment state]
        S8[Maintain audit and KPI data]
    end

    subgraph DOC["Doctor"]
        D1[View assigned patient]
        D2[Record symptoms and diagnosis]
        D3[Add optional prescription]
        D4[Submit consultation]
    end

    subgraph ADM["Administrator"]
        A1[Review reliability dashboard]
        A2[Review audit and failure records]
        A3[Create verified backup]
    end

    P1 --> P2
    P2 --> R1
    R1 --> S1
    S1 --> R2
    R2 --> S2
    S2 --> S3

    S3 --> D1
    D1 --> P3
    P3 --> D2
    D2 --> D3
    D3 --> D4
    D4 --> S4

    S4 --> S5
    S5 --> S6
    S6 --> R3
    R3 --> P4
    P4 --> R4
    R4 --> S7
    S7 --> P5

    S1 -.-> S8
    S3 -.-> S8
    S5 -.-> S8
    S7 -.-> S8

    S8 -.-> A1
    A1 --> A2
    A2 --> A3
```

Administrator monitoring and backup activities are
independent of individual patient visit completion.

## 3. Appointment State Diagram

```mermaid
stateDiagram-v2

    [*] --> CHECKED_IN: Valid walk-in assignment

    CHECKED_IN --> COMPLETED: Assigned doctor completes consultation
    CHECKED_IN --> CANCELLED: Receptionist cancels assignment

    BOOKED --> CANCELLED: Eligible legacy cancellation

    COMPLETED --> [*]
    CANCELLED --> [*]
```

## 4. Billing State Diagram

```mermaid
stateDiagram-v2

    [*] --> PENDING: Consultation completed
    PENDING --> PAID: Authorized payment recording
    PAID --> [*]
```

## 5. Backup and Recovery Workflow

```mermaid
flowchart TD

    START([Administrator requests backup])
    AUTH{Authorized administrator?}
    BACKUP[Create SQLite backup]
    VERIFY{Integrity and foreign keys valid?}
    SAVE[Retain verified backup]
    AUDIT[Record backup audit action]
    FAIL[Report failure and remove partial backup]

    START --> AUTH
    AUTH -->|No| DENIED[Access denied]
    AUTH -->|Yes| BACKUP
    BACKUP --> VERIFY
    VERIFY -->|No| FAIL
    VERIFY -->|Yes| SAVE
    SAVE --> AUDIT

    RESTORE([Technical operator requests restore])
    OFFLINE{Offline confirmation supplied?}
    SOURCE{Backup valid?}
    SAFETY[Create verified safety backup]
    SAFETYOK{Safety backup successful?}
    COPY[Restore selected database]
    CHECK{Restored database valid?}
    LOG[Record successful restoration]
    END([Recovery completed])

    RESTORE --> OFFLINE
    OFFLINE -->|No| STOP[Reject restoration]
    OFFLINE -->|Yes| SOURCE
    SOURCE -->|No| STOP
    SOURCE -->|Yes| SAFETY
    SAFETY --> SAFETYOK
    SAFETYOK -->|No| STOP
    SAFETYOK -->|Yes| COPY
    COPY --> CHECK
    CHECK -->|No| ERROR[Report restoration failure]
    CHECK -->|Yes| LOG
    LOG --> END
```

## 6. Reliability Notes

- Offline confirmation is supplied by the operator.
- It does not automatically stop active application users.
- Restoration failure after database replacement does
  not currently trigger automatic rollback.
- The diagrams do not imply production-grade recovery.
- Backup and recovery operations were demonstrated
  using an isolated database.


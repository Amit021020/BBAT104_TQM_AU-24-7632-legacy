# As-Is OPD Process

## Hypothetical Manual Hospital Workflow

```mermaid
flowchart TD

    START([Patient arrives])
    SEARCH[Search manual patient records]
    EXISTS{Existing patient found?}
    REG[Record patient details manually]
    SELECT[Retrieve existing record]
    ASSIGN[Manually assign doctor]
    WAIT[Patient waits]
    CONSULT[Doctor consultation]
    RX[Prepare prescription if required]
    BILL[Calculate consultation charges]
    PAY[Collect and record payment]
    STORE[Store paper records]
    END([Visit completed])

    START --> SEARCH
    SEARCH --> EXISTS
    EXISTS -->|No| REG
    EXISTS -->|Yes| SELECT
    REG --> ASSIGN
    SELECT --> ASSIGN
    ASSIGN --> WAIT
    WAIT --> CONSULT
    CONSULT --> RX
    RX --> BILL
    BILL --> PAY
    PAY --> STORE
    STORE --> END

    REG -.-> R1[Duplicate or invalid patient record]
    ASSIGN -.-> R2[Assignment conflict]
    WAIT -.-> R3[Unmeasured delay]
    CONSULT -.-> R4[Incomplete documentation]
    BILL -.-> R5[Incorrect charge]
    PAY -.-> R6[Payment recording error]
    STORE -.-> R7[Record loss]

    classDef risk fill:#fee2e2,stroke:#dc2626,color:#991b1b
    class R1,R2,R3,R4,R5,R6,R7 risk
```

## Interpretation

Red nodes represent potential process failure points.

The diagram is an academic As-Is scenario and is not
based on direct observation of a specific hospital.


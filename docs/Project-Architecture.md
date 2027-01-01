**# IBM QRadar SIEM Lab - Project Architecture**



**## 1. Introduction**



**This document describes the architecture and workflow of the IBM QRadar SIEM Lab.**



**The project demonstrates SIEM monitoring concepts through security event processing, log analysis, offense investigation, event correlation, and incident investigation.**



**Python-based automation is used to analyze security event datasets and generate potential security alerts.**



**## 2. Architecture Overview**



**The project follows a structured security event analysis and investigation workflow.**



**### High-Level Architecture**



**```text**

&#x20;      **Security Event Dataset**

&#x20;                **|**

&#x20;                **v**

&#x20;       **CSV Event Collection**

&#x20;                **|**

&#x20;                **v**

&#x20;        **Event Processing**

&#x20;                **|**

&#x20;         **+------+------+**

&#x20;         **|             |**

&#x20;         **v             v**

&#x20;   **Log Analysis   Offense Investigation**

&#x20;         **|             |**

&#x20;         **+------+------+**

&#x20;                **|**

&#x20;                **v**

&#x20;        **Event Correlation**

&#x20;                **|**

&#x20;                **v**

&#x20;      **Suspicious Activity Detection**

&#x20;                **|**

&#x20;                **v**

&#x20;       **Security Alert Generation**

&#x20;                **|**

&#x20;                **v**

&#x20;      **Incident Investigation**

&#x20;                **|**

&#x20;                **v**

&#x20;      **Investigation Documentation**

**```**



**## 3. Architecture Components**



**### 3.1 Security Event Dataset**



**The raw security event dataset contains authentication and security-related records.**



**Important attributes include:**



**- Timestamp**

**- Event ID**

**- Username**

**- Source IP address**

**- Destination IP address**

**- Event name**

**- Severity**

**- Action**



**Dataset location:**



**`data/raw/offense-events.csv`**



**### 3.2 Event Processing**



**Python scripts process the security event dataset and extract relevant information.**



**The CSV module is used to read and process structured event records.**



**### 3.3 Log Source Analysis**



**The log source analysis component examines available security event information and supports the identification of relevant event sources.**



**Script:**



**`scripts/analyze\_log\_sources.py`**



**### 3.4 Offense Investigation**



**The offense investigation component analyzes security events and helps identify suspicious activities.**



**Script:**



**`scripts/investigate\_offenses.py`**



**### 3.5 Event Correlation Engine**



**The custom correlation engine groups authentication events using:**



**- Source IP address**

**- Username**



**It analyzes failed authentication attempts and checks for successful authentication activity.**



**Detection threshold:**



**`FAILURE\_THRESHOLD = 5`**



**Script:**



**`scripts/correlation\_engine.py`**



**### 3.6 Security Alert Generation**



**When the configured failure threshold is reached, the correlation engine generates a potential brute-force activity alert.**



**The alert contains:**



**- Source IP address**

**- Username**

**- Failed authentication count**

**- Successful login indicator**

**- Destination IP address**

**- Alert type**

**- Priority**



**Output location:**



**`data/processed/correlation-alerts.csv`**



**### 3.7 Incident Investigation**



**The investigation component provides a structured approach to reviewing suspicious activities.**



**It includes:**



**- Alert identification**

**- Event analysis**

**- Evidence collection**

**- Incident classification**

**- MITRE ATT\&CK mapping**

**- Response recommendations**



**## 4. Data Flow**



**The project follows these data processing stages:**



**| Stage | Component | Function |**

**|---|---|---|**

**| 1 | Raw Dataset | Stores security event records |**

**| 2 | Event Processing | Reads and processes CSV records |**

**| 3 | Log Analysis | Examines security event information |**

**| 4 | Offense Investigation | Reviews suspicious security events |**

**| 5 | Correlation Engine | Groups related authentication events |**

**| 6 | Detection | Identifies potential brute-force patterns |**

**| 7 | Alert Generation | Produces structured CSV alerts |**

**| 8 | Investigation | Supports incident analysis and documentation |**



**## 5. Event Correlation Logic**



**The correlation engine uses source IP addresses and usernames to group related authentication events.**



**The detection process includes:**



**1. Read security event records.**

**2. Group events using source IP and username.**

**3. Sort events by timestamp.**

**4. Identify failed authentication attempts.**

**5. Identify successful authentication events.**

**6. Compare failed attempts against the configured threshold.**

**7. Generate potential brute-force alerts.**



**### Detection Logic**



**```python**

**if len(failed\_events) >= FAILURE\_THRESHOLD:**

&#x20;   **alert = {**

&#x20;       **"source\_ip": source\_ip,**

&#x20;       **"username": username,**

&#x20;       **"failed\_attempts": len(failed\_events),**

&#x20;       **"successful\_login": "Yes" if successful\_events else "No",**

&#x20;       **"alert\_type": "Potential Brute-Force Activity",**

&#x20;       **"priority": "High"**

&#x20;   **}**

**```**



**## 6. Security Detection Scenario**



**The project uses an illustrative brute-force investigation scenario.**



**Example:**



**| Attribute | Sample Value |**

**|---|---|**

**| Source IP | 203.0.113.25 |**

**| Username | admin |**

**| Failed Attempts | 5 or more |**

**| Alert Type | Potential Brute-Force Activity |**

**| Priority | High |**



**Actual findings depend on the records available in the input dataset.**



**## 7. MITRE ATT\&CK Integration**



**The project references relevant MITRE ATT\&CK techniques for investigation.**



**| Technique | ID | Description |**

**|---|---|---|**

**| Brute Force | T1110 | Repeated authentication attempts |**

**| Password Guessing | T1110.001 | Potential password guessing |**

**| Valid Accounts | T1078 | Potential misuse of legitimate accounts |**



**These mappings support investigation and do not independently confirm an attack.**



**## 8. Project Directory Structure**



**```text**

**IBM-QRadar-SIEM-Lab/**

**│**

**├── data/**

**│   ├── raw/**

**│   │   └── offense-events.csv**

**│   │**

**│   └── processed/**

**│       └── correlation-alerts.csv**

**│**

**├── scripts/**

**│   ├── analyze\_log\_sources.py**

**│   ├── investigate\_offenses.py**

**│   └── correlation\_engine.py**

**│**

**├── docs/**

**│   ├── QRadar-Architecture.md**

**│   ├── Events-vs-Offenses.md**

**│   ├── Incident-Investigation-Workflow.md**

**│   ├── QRadar-Incident-Response.md**

**│   └── Project-Architecture.md**

**│**

**├── reports/**

**│   ├── day-05/**

**│   └── day-06/**

**│       └── Final-Project-Report.md**

**│**

**├── screenshots/**

**│   ├── day-05/**

**│   └── day-06/**

**│**

**└── README.md**

**```**



**## 9. Technologies and Tools**



**- Python 3**

**- IBM QRadar SIEM Concepts**

**- CSV Data Processing**

**- Git**

**- GitHub**

**- PowerShell**

**- MITRE ATT\&CK Framework**

**- Markdown Documentation**



**## 10. Architecture Benefits**



**- Structured security event analysis.**

**- Automated authentication event correlation.**

**- Identification of suspicious login patterns.**

**- Centralized alert output.**

**- Improved incident investigation documentation.**

**- Reusable Python-based analysis components.**



**## 11. Future Improvements**



**- Real-time log ingestion.**

**- Advanced event correlation.**

**- Time-window-based brute-force detection.**

**- Threat intelligence integration.**

**- Automated incident prioritization.**

**- SIEM monitoring dashboard.**

**- Integration with a live IBM QRadar environment.**



**## 12. Conclusion**



**The IBM QRadar SIEM Lab demonstrates a structured approach to security event analysis and incident investigation.**



**The architecture combines Python-based event processing, correlation logic, potential threat detection, and incident documentation to demonstrate practical SIEM investigation concepts.**



**This project provides a foundation for further development in security monitoring and SOC operations.**



**## 13. Disclaimer**



**This project is an educational SIEM investigation lab using sample security event datasets and Python-based analysis.**



**It demonstrates IBM QRadar concepts and does not represent a production IBM QRadar deployment.**


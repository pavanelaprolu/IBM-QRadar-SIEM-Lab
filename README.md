# IBM QRadar SIEM Lab

### Security Monitoring | Log Analysis | Offense Investigation | Threat Detection

A hands-on Security Information and Event Management (SIEM) investigation lab demonstrating IBM QRadar concepts through Python-based security log analysis, event correlation, suspicious activity detection, and incident response documentation.

---

## Project Overview

The IBM QRadar SIEM Lab is designed to demonstrate practical security monitoring and incident investigation workflows.

This project focuses on analyzing authentication events, identifying suspicious login patterns, investigating potential brute-force activity, and generating structured security alerts using Python.

It provides hands-on exposure to SIEM concepts and security analyst investigation techniques.

## Project Objectives

- Understand SIEM monitoring and investigation concepts.
- Analyze security event logs.
- Investigate suspicious authentication activities.
- Identify repeated failed login attempts.
- Develop a Python-based event correlation engine.
- Generate potential security alerts.
- Apply MITRE ATT&CK framework concepts.
- Document incident investigation and response procedures.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Security event analysis and automation |
| IBM QRadar Concepts | SIEM investigation workflows |
| CSV | Security event datasets |
| Git | Version control |
| GitHub | Project hosting and portfolio |
| PowerShell | Development and execution |
| MITRE ATT&CK | Threat technique mapping |
| Markdown | Technical documentation |

## Project Architecture

```text
Security Event Dataset
        |
        v
CSV Event Processing
        |
        v
Log Source Analysis
        |
        v
Offense Investigation
        |
        v
Event Correlation Engine
        |
        v
Suspicious Activity Detection
        |
        v
Security Alert Generation
        |
        v
Incident Investigation
        |
        v
Final Investigation Reports
```

## Project Structure

```text
IBM-QRadar-SIEM-Lab/
│
├── data/
│   ├── raw/
│   │   └── offense-events.csv
│   │
│   └── processed/
│       └── correlation-alerts.csv
│
├── scripts/
│   ├── analyze_log_sources.py
│   ├── investigate_offenses.py
│   └── correlation_engine.py
│
├── docs/
│   ├── QRadar-Architecture.md
│   ├── Events-vs-Offenses.md
│   ├── Incident-Investigation-Workflow.md
│   └── QRadar-Incident-Response.md
│
├── reports/
│   ├── day-01/
│   ├── day-05/
│   └── day-06/
│       └── Final-Project-Report.md
│
├── screenshots/
│   ├── day-05/
│   └── day-06/
│
└── README.md
```

*The structure above summarizes the main project components. Additional existing files and folders may also be present.*

## Key Features

### 1. Security Log Analysis

- Processes security event datasets.
- Examines authentication activities.
- Analyzes source and destination IP addresses.
- Identifies relevant event attributes.

### 2. Offense Investigation

- Examines suspicious security events.
- Reviews event severity.
- Supports investigation of potential security incidents.
- Organizes investigation findings.

### 3. Event Correlation Engine

A custom Python correlation engine groups authentication events using:

- Source IP address.
- Username.
- Authentication action.

It identifies repeated failed authentication attempts using a configurable threshold.

```python
FAILURE_THRESHOLD = 5
```

When the threshold is reached, the engine generates a potential brute-force activity alert.

### 4. Security Alert Generation

The correlation engine generates structured alerts containing:

- Source IP address.
- Username.
- Number of failed attempts.
- Successful login indicator.
- Destination IP address.
- Alert type.
- Priority.

Generated alerts are saved in:

```text
data/processed/correlation-alerts.csv
```

### 5. Incident Investigation

The project includes documentation covering:

- Incident identification.
- Security event analysis.
- Evidence collection.
- Incident classification.
- MITRE ATT&CK mapping.
- Incident response recommendations.

## MITRE ATT&CK Mapping

| Technique | Technique ID | Description |
|---|---|---|
| Brute Force | T1110 | Repeated authentication attempts |
| Password Guessing | T1110.001 | Potential password guessing |
| Valid Accounts | T1078 | Potential misuse of legitimate accounts |

These are relevant investigation mappings, not confirmed attacker techniques.

## Installation and Execution

### Prerequisites

- Python 3.x
- Git
- Windows PowerShell or compatible terminal

### Step 1: Clone Repository

```bash
git clone https://github.com/pavanelaprolu/IBM-QRadar-SIEM-Lab.git
```

### Step 2: Navigate to Project

```bash
cd IBM-QRadar-SIEM-Lab
```

### Step 3: Run Log Source Analysis

```bash
python scripts/analyze_log_sources.py
```

### Step 4: Run Offense Investigation

```bash
python scripts/investigate_offenses.py
```

### Step 5: Run Correlation Engine

```bash
python scripts/correlation_engine.py
```

### Step 6: Review Generated Alerts

```bash
Get-Content data/processed/correlation-alerts.csv
```

## Project Development Timeline

| Day | Activities |
|---|---|
| Day 01 | Project initialization and setup |
| Day 02 | Security event analysis |
| Day 03 | Offense investigation |
| Day 04 | Event correlation and detection |
| Day 05 | Incident investigation and documentation |
| Day 06 | Final validation and project documentation |

## Skills Demonstrated

- SIEM Monitoring Concepts
- Security Event Analysis
- Log Investigation
- Offense Investigation
- Event Correlation
- Brute-Force Detection
- Python Automation
- CSV Data Processing
- Incident Investigation
- MITRE ATT&CK Framework
- Technical Documentation
- Git and GitHub

## Future Enhancements

- Real-time security log ingestion.
- Advanced correlation rules.
- Automated alert prioritization.
- Threat intelligence integration.
- Security monitoring dashboard.
- Integration with a live IBM QRadar environment.

## Project Disclaimer

This is an educational SIEM investigation lab developed using sample security event datasets and Python-based analysis.

The project demonstrates IBM QRadar SIEM concepts and investigation workflows. It does not represent a production IBM QRadar deployment.

## Author

**Pavan Kumar Elaprolu**

GitHub: [pavanelaprolu](https://github.com/pavanelaprolu)

---

**Project:** IBM QRadar SIEM Lab

**Focus:** Security Monitoring, Threat Detection and Incident Investigation
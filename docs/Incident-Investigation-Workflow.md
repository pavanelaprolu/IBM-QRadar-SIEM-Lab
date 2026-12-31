**# Security Incident Investigation Workflow**



**## 1. Introduction**



**This document describes the security incident investigation workflow used in the IBM QRadar SIEM Lab.**



**The workflow focuses on identifying suspicious activities, analyzing security events, investigating potential threats, and documenting incident findings.**



**## 2. Investigation Objectives**



**- Identify suspicious login activities.**

**- Investigate repeated authentication failures.**

**- Detect potential brute-force attacks.**

**- Correlate related security events.**

**- Identify affected users and systems.**

**- Assess incident severity and potential impact.**

**- Recommend appropriate security response actions.**



**## 3. Incident Investigation Process**



**### Step 1: Alert Identification**



**Security alerts are generated through event monitoring and correlation rules.**



**The correlation engine identifies suspicious authentication patterns based on predefined thresholds.**



**### Step 2: Event Analysis**



**Analyze the following event attributes:**



**- Timestamp**

**- Event ID**

**- Username**

**- Source IP address**

**- Destination IP address**

**- Event name**

**- Severity**

**- Action**



**### Step 3: Event Correlation**



**Group security events using source IP addresses and usernames.**



**Identify repeated authentication failures and check whether successful authentication events occurred.**



**### Step 4: Threat Identification**



**Investigate suspicious activities such as:**



**- Multiple failed login attempts.**

**- Repeated authentication requests.**

**- Suspicious source IP addresses.**

**- Potential unauthorized account access.**

**- Successful login following repeated failures.**



**### Step 5: Incident Classification**



**Classify incidents based on severity and potential impact.**



**| Severity | Description |**

**|---|---|**

**| Critical | Confirmed major security compromise |**

**| High | Potential account compromise or serious threat |**

**| Medium | Suspicious activity requiring investigation |**

**| Low | Minor security event |**



**### Step 6: Evidence Collection**



**Collect and preserve relevant security evidence, including:**



**- Original security event records.**

**- Correlated alert reports.**

**- Source and destination IP addresses.**

**- Authentication activity.**

**- Investigation timestamps.**



**### Step 7: Incident Documentation**



**Document investigation findings, affected assets, evidence, severity, and recommended response actions.**



**### Step 8: Incident Response**



**Recommend appropriate containment, investigation, recovery, and monitoring activities.**



**## 4. Investigation Tools**



**- IBM QRadar SIEM concepts**

**- Python**

**- CSV event datasets**

**- Python CSV module**

**- Custom correlation engine**

**- MITRE ATT\&CK Framework**



**## 5. Expected Outcome**



**This workflow provides a structured approach to investigating suspicious security events and supports consistent incident documentation.**



**## 6. Conclusion**



**A systematic investigation workflow helps security analysts identify potential threats, correlate related events, assess risks, and recommend appropriate incident response measures.**




**# IBM QRadar – Log Source Analysis**



**## 1. Introduction**



**Log sources are systems, devices, or applications that generate security events and send them to a SIEM platform.**



**IBM QRadar collects and analyzes security events from multiple log sources to provide centralized security monitoring.**



**## 2. Types of Log Sources**



**### 2.1 Windows Server**

**- Generates Windows security events.**

**- Records successful and failed authentication attempts.**

**- Helps identify suspicious account activities.**



**### 2.2 Linux Server**

**- Generates system and authentication logs.**

**- Records SSH login activities.**

**- Helps detect unauthorized access attempts.**



**### 2.3 Firewall**

**- Records incoming and outgoing network connections.**

**- Identifies allowed and blocked traffic.**

**- Helps investigate suspicious network connections.**



**### 2.4 IDS/IPS**

**- Detects suspicious network activities.**

**- Identifies potential attacks.**

**- Generates security alerts for investigation.**



**## 3. Log Source Analysis Fields**



**The sample dataset contains:**



**- Timestamp**

**- Log Source**

**- Device Type**

**- Event Name**

**- Username**

**- Source IP**

**- Destination IP**

**- Severity**

**- Action**



**## 4. Sample Security Events**



**| Log Source | Event | Severity |**

**|---|---|---|**

**| Windows Server | Failed Login | High |**

**| Linux Server | SSH Login Failure | High |**

**| Firewall | Port Scan Detected | Critical |**

**| IDS/IPS | SQL Injection Attempt | Critical |**



**## 5. Importance of Log Source Analysis**



**- Centralized security monitoring.**

**- Identification of suspicious activities.**

**- Authentication failure investigation.**

**- Network traffic monitoring.**

**- Security incident detection.**



**## 6. SOC Analyst Investigation Approach**



**1. Identify the log source.**

**2. Review the event timestamp.**

**3. Analyze source and destination IP addresses.**

**4. Examine event descriptions.**

**5. Evaluate severity and action.**

**6. Identify suspicious patterns.**

**7. Document investigation findings.**



**## 7. Conclusion**



**Log source analysis is an important SIEM monitoring activity. Understanding different log sources helps SOC analysts investigate authentication events, network activities, and potential security threats.**



**Note: This lab uses simulated log records for educational analysis.**




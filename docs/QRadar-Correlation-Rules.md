

**# IBM QRadar – Correlation Rules and Detection Logic**



**## 1. Introduction**



**Correlation rules are used in SIEM platforms to identify suspicious activities by evaluating security events against predefined conditions.**



**IBM QRadar uses rules and building blocks to evaluate incoming events and flows and identify potentially suspicious behavior.**



**## 2. Purpose of Correlation Rules**



**- Identify suspicious authentication patterns.**

**- Detect repeated failed login attempts.**

**- Identify unusual network activities.**

**- Correlate related security events.**

**- Generate alerts and contribute to offense creation.**



**## 3. Common Detection Scenarios**



**### 3.1 Brute-Force Detection**



**Identifies repeated failed authentication attempts from the same source IP address targeting an account.**



**### 3.2 Port Scan Detection**



**Identifies suspicious connection attempts involving multiple ports or destinations.**



**### 3.3 Suspicious Login Detection**



**Identifies unusual authentication activities that require additional investigation.**



**### 3.4 Repeated Firewall Violations**



**Identifies repeated blocked connections or suspicious network traffic.**



**## 4. Sample Brute-Force Detection Logic**



**Detection Condition:**



**- Monitor failed authentication events.**

**- Group events by source IP and username.**

**- Count failed authentication attempts.**

**- Trigger a simulated alert when attempts reach the configured threshold.**



**Example:**



**Threshold: 5 failed attempts.**



**If an IP address generates 5 or more failed login attempts against the same username, flag the activity for investigation.**



**## 5. Correlation Workflow**



**1. Collect security events.**

**2. Normalize event information.**

**3. Evaluate event conditions.**

**4. Correlate related activities.**

**5. Identify suspicious patterns.**

**6. Generate detection alerts.**

**7. Investigate potential offenses.**



**## 6. Importance in SOC Operations**



**Correlation rules help SOC analysts reduce manual monitoring effort, identify suspicious activity patterns, and prioritize potential security incidents.**



**## 7. Conclusion**



**Correlation rules are an important component of SIEM detection engineering. Properly configured rules help identify suspicious activities and support security incident investigation.**



**Note: This document describes QRadar correlation concepts. The detection logic implemented in this educational project is a Python simulation, not a deployed QRadar rule.**




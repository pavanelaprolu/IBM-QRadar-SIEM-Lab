**# IBM QRadar: Events vs Offenses**



**## 1. Introduction**



**IBM QRadar uses security events and offenses to monitor and investigate suspicious activities across an organization's IT infrastructure.**



**Events and offenses are related concepts, but they serve different purposes.**



**## 2. What are Events?**



**An event represents an individual activity recorded by a security device or system.**



**Examples:**

**- Successful user login.**

**- Failed login attempt.**

**- Firewall connection blocked.**

**- Antivirus detection.**

**- User account modification.**



**Events provide raw security activity information for monitoring and analysis.**



**## 3. What are Offenses?**



**An offense represents a collection of related security activities that QRadar identifies as potentially suspicious based on configured correlation rules and offense processing logic.**



**Examples:**

**- Multiple failed login attempts.**

**- Suspicious authentication activities.**

**- Potential port scanning.**

**- Repeated firewall violations.**



**Offenses help SOC analysts prioritize and investigate potential security threats.**



**## 4. Key Differences**



**| Feature | Events | Offenses |**

**|---|---|---|**

**| Meaning | Individual security activity | Potential security incident |**

**| Purpose | Record system activity | Highlight suspicious activity |**

**| Generation | Produced by log sources | Created through QRadar offense processing |**

**| Analysis | Event-level analysis | Investigation of related activities |**

**| Priority | Individual event significance | Offense magnitude and priority |**



**## 5. Example Scenario**



**A user account experiences multiple failed login attempts.**



**Event 1: Failed login attempt.**



**Event 2: Failed login attempt.**



**Event 3: Failed login attempt.**



**Event 4: Failed login attempt.**



**If the configured QRadar detection logic identifies this activity as suspicious, the related events may contribute to an offense.**



**The SOC analyst can investigate the offense by reviewing:**

**- Source IP address.**

**- Destination IP address.**

**- Username.**

**- Event timestamps.**

**- Related log sources.**

**- Event details.**



**## 6. Importance for SOC Analysts**



**Understanding events and offenses helps analysts:**



**- Identify suspicious behavior.**

**- Investigate repeated authentication failures.**

**- Analyze related security activities.**

**- Prioritize potential incidents.**

**- Improve threat detection and response.**



**## 7. Conclusion**



**Events represent individual security activities, whereas offenses help analysts investigate potentially suspicious patterns of activity. Both are important for effective SIEM monitoring and incident investigation.**


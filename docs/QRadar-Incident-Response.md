**# IBM QRadar SIEM - Incident Response Procedure**



**## 1. Overview**



**This document describes the incident response procedure followed in the IBM QRadar SIEM Lab.**



**The objective is to investigate suspicious security events and recommend appropriate actions to reduce potential security risks.**



**## 2. Incident Scenario**



**A potential brute-force attack is identified through repeated failed authentication attempts against a user account.**



**The investigation focuses on identifying the source of suspicious login attempts and determining whether a successful login occurred.**



**## 3. Incident Detection**



**The custom Python correlation engine analyzes authentication events from the security event dataset.**



**Detection criteria:**



**- Repeated failed login attempts.**

**- Multiple events associated with the same source IP.**

**- Activity targeting the same username.**

**- Successful authentication following failed attempts.**



**## 4. Incident Investigation**



**The security analyst should examine:**



**1. Source IP address.**

**2. Target username.**

**3. Number of failed login attempts.**

**4. Successful authentication events.**

**5. Event timestamps.**

**6. Destination IP address.**

**7. Event severity.**



**## 5. MITRE ATT\&CK Mapping**



**| Technique ID | Technique | Description |**

**|---|---|---|**

**| T1110 | Brute Force | Repeated authentication attempts |**

**| T1110.001 | Password Guessing | Attempting multiple passwords |**

**| T1078 | Valid Accounts | Potential misuse of legitimate accounts |**



**Note: These mappings are investigative possibilities, not confirmed attacker techniques without supporting evidence.**



**## 6. Incident Response Actions**



**### Identification**



**Identify suspicious authentication patterns through event analysis and correlation.**



**### Containment**



**- Temporarily disable or restrict a compromised account when authorized.**

**- Block confirmed malicious source addresses according to organizational policy.**

**- Restrict suspicious authentication activity.**



**### Eradication**



**- Reset affected account credentials.**

**- Remove unauthorized access.**

**- Review authentication configurations.**



**### Recovery**



**- Restore legitimate account access.**

**- Verify account security.**

**- Monitor subsequent authentication events.**



**### Lessons Learned**



**- Review authentication security policies.**

**- Implement account lockout controls.**

**- Enable multi-factor authentication.**

**- Improve security monitoring and alert thresholds.**



**## 7. Incident Response Recommendations**



**- Enforce strong password policies.**

**- Enable multi-factor authentication.**

**- Monitor repeated login failures.**

**- Maintain centralized security logs.**

**- Investigate suspicious authentication patterns.**

**- Escalate confirmed incidents to the security response team.**



**## 8. Conclusion**



**The incident response procedure provides a structured approach to investigating potential brute-force attacks using SIEM monitoring and event correlation concepts.**



**This procedure supports security monitoring, incident investigation, and threat response activities within the IBM QRadar SIEM Lab.**


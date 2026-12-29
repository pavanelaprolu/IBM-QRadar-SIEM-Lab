

**# Day 3 – QRadar Offense Investigation Report**



**## 1. Investigation Overview**



**Investigation Type: Suspected Brute-Force Login Activity**



**Platform: IBM QRadar SIEM Concepts**



**Investigation Status: Simulated Investigation**



**## 2. Objective**



**To investigate suspicious authentication activities using simulated security events and identify potential brute-force login patterns.**



**## 3. Dataset Summary**



**Total Events Analyzed: 12**



**Failed Authentication Attempts: 8**



**Successful Login Events: 3**



**Suspicious Authentication Cases: 1**



**## 4. Suspicious Activity Details**



**| Field | Finding |**

**|---|---|**

**| Username | admin |**

**| Source IP | 203.0.113.25 |**

**| Destination IP | 192.168.1.10 |**

**| Failed Attempts | 8 |**

**| Subsequent Successful Login | Yes |**

**| Assessment | High-priority investigation |**



**## 5. Investigation Findings**



**1. Eight failed login attempts originated from the same source IP.**

**2. All attempts targeted the admin account.**

**3. A successful login followed the failed attempts.**

**4. The authentication pattern requires further investigation.**

**5. The activity may indicate brute-force attempts or compromised credentials.**



**## 6. Risk Assessment**



**Risk Level: High Investigation Priority**



**Reason:**

**Repeated authentication failures followed by successful access to an administrator account could indicate unauthorized access.**



**This is a preliminary assessment, not confirmation of a compromise.**



**## 7. Recommended Actions**



**- Verify the successful login with the account owner.**

**- Review authentication logs for additional suspicious activity.**

**- Investigate the source IP using authorized threat intelligence.**

**- Check for unusual administrator account changes.**

**- Escalate the case if unauthorized access is confirmed.**



**## 8. Tools Used**



**- Python**

**- CSV Security Event Dataset**

**- PowerShell**

**- Git and GitHub**



**## 9. Conclusion**



**The investigation identified one suspicious authentication pattern involving eight failed login attempts followed by a successful login.**



**The findings demonstrate how SOC analysts can identify and investigate potential brute-force activity using security event data.**



**Note: This is a simulated educational investigation. No live IBM QRadar offense was created.**



**Status: Completed**




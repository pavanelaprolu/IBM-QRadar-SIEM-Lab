

**# QRadar Brute-Force Detection Logic**



**## 1. Detection Objective**



**Identify repeated failed authentication attempts targeting the same account from a common source IP address.**



**## 2. Detection Parameters**



**| Parameter | Configuration |**

**|---|---|**

**| Event Type | Failed Login |**

**| Grouping Field | Source IP + Username |**

**| Failure Threshold | 5 |**

**| Alert Priority | High |**

**| Detection Type | Threshold-Based |**



**## 3. Detection Workflow**



**1. Read authentication event records.**

**2. Group events by source IP and username.**

**3. Count failed authentication attempts.**

**4. Compare the count against the configured threshold.**

**5. Generate an alert when the threshold is reached or exceeded.**

**6. Record investigation details in the alert report.**



**## 4. Sample Detection Result**



**Source IP: 203.0.113.25**



**Username: admin**



**Failed Attempts: 8**



**Successful Login: Yes**



**Detection Result: Potential Brute-Force Activity**



**Priority: High**



**## 5. SOC Analyst Response**



**- Validate the authentication activity.**

**- Check whether the successful login was authorized.**

**- Review account activity.**

**- Investigate the source IP.**

**- Escalate suspicious activity according to incident response procedures.**



**## 6. Limitations**



**This implementation uses a static sample dataset and counts all matching failed events. It does not implement time-window-based correlation, QRadar CRE rule deployment, or actual QRadar offense generation.**



**## 7. Conclusion**



**Threshold-based correlation can help identify repeated authentication failures and support SOC investigation workflows.**




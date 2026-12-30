

**# Day 4 – Correlation Rule and Detection Engineering Report**



**## 1. Objective**



**To understand SIEM correlation concepts and implement a Python-based threshold detection engine for identifying suspicious authentication patterns.**



**## 2. Tasks Completed**



**- Studied SIEM correlation rule concepts.**

**- Documented brute-force detection logic.**

**- Implemented a Python correlation engine.**

**- Grouped authentication events by source IP and username.**

**- Configured a threshold of five failed attempts.**

**- Generated simulated security alerts.**

**- Exported correlation results into a CSV report.**



**## 3. Detection Configuration**



**| Parameter | Value |**

**|---|---|**

**| Detection Scenario | Brute-Force Activity |**

**| Failure Threshold | 5 |**

**| Grouping | Source IP and Username |**

**| Alert Priority | High |**



**## 4. Detection Results**



**| Parameter | Result |**

**|---|---|**

**| Source IP | 203.0.113.25 |**

**| Username | admin |**

**| Failed Attempts | 8 |**

**| Successful Login | Yes |**

**| Alerts Generated | 1 |**



**## 5. Investigation Findings**



**The correlation engine identified eight failed authentication attempts against the administrator account from the same source IP.**



**A successful login event was also present for the same account and source IP.**



**This activity was flagged as potential brute-force activity requiring further investigation.**



**## 6. Tools Used**



**- Python**

**- CSV**

**- PowerShell**

**- Git**

**- GitHub**



**## 7. Learning Outcomes**



**- Understood SIEM correlation concepts.**

**- Learned threshold-based detection.**

**- Developed a basic security correlation engine.**

**- Generated simulated security alerts.**

**- Improved security event analysis skills.**



**## 8. Conclusion**



**Day 4 demonstrated how threshold-based correlation logic can identify suspicious authentication patterns and generate alerts for SOC investigation.**



**Note: This is an educational Python simulation using sample logs. No native IBM QRadar correlation rule or live offense was deployed.**



**Status: Completed**




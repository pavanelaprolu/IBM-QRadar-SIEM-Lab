**# Day 05 - Security Incident Investigation Report**



**## Project Information**



**| Field | Details |**

**|---|---|**

**| Project | IBM QRadar SIEM Lab |**

**| Day | 05 |**

**| Activity | Security Incident Investigation |**

**| SIEM Platform | IBM QRadar Concepts |**

**| Analysis Tool | Python Correlation Engine |**

**| Incident Type | Potential Brute-Force Attack |**

**| Status | Investigation Documentation Completed |**



**## 1. Executive Summary**



**This investigation focuses on analyzing suspicious authentication activities and identifying potential brute-force attacks using security event correlation.**



**A custom Python correlation engine is used to group authentication events based on source IP addresses and usernames.**



**The investigation examines repeated failed login attempts and checks for successful authentication events.**



**## 2. Incident Details**



**The following values represent an illustrative investigation scenario and must be validated against the actual dataset.**



**| Attribute | Sample Value |**

**|---|---|**

**| Source IP | 203.0.113.25 |**

**| Target Username | admin |**

**| Failed Attempts | 8 |**

**| Successful Login | Yes |**

**| Incident Type | Potential Brute-Force Activity |**

**| Priority | High |**



**## 3. Investigation Methodology**



**The following activities were performed:**



**1. Reviewed the authentication event dataset.**

**2. Identified relevant CSV event attributes.**

**3. Grouped events by source IP and username.**

**4. Analyzed failed authentication attempts.**

**5. Checked for successful authentication events.**

**6. Applied a predefined failure threshold.**

**7. Generated correlation alerts.**

**8. Documented investigation procedures and response recommendations.**



**## 4. Evidence Analysis**



**The investigation considers the following evidence:**



**- Authentication failure records.**

**- Successful authentication records.**

**- Source and destination IP addresses.**

**- Username associated with the activity.**

**- Event timestamps.**

**- Correlation engine output.**



**The evidence should be reviewed before confirming unauthorized access.**



**## 5. MITRE ATT\&CK Mapping**



**| Technique | ID | Relevance |**

**|---|---|---|**

**| Brute Force | T1110 | Repeated authentication attempts |**

**| Password Guessing | T1110.001 | Possible password guessing activity |**

**| Valid Accounts | T1078 | Relevant if unauthorized use of a valid account is confirmed |**



**## 6. Risk Assessment**



**Potential risks include:**



**- Unauthorized account access.**

**- Compromised user credentials.**

**- Unauthorized access to internal systems.**

**- Potential misuse of administrative privileges.**



**## 7. Recommended Response**



**- Investigate the source of suspicious authentication activity.**

**- Verify whether successful authentication was legitimate.**

**- Reset credentials if compromise is confirmed.**

**- Enable multi-factor authentication.**

**- Review account activity and access permissions.**

**- Monitor repeated authentication failures.**

**- Escalate confirmed incidents to the security team.**



**## 8. Investigation Outcome**



**The correlation engine supports identification of suspicious authentication patterns and generates alerts based on the configured threshold.**



**Final incident confirmation requires validation of the original security event records and additional investigation.**



**## 9. Conclusion**



**Day 05 focused on security incident investigation, brute-force activity analysis, MITRE ATT\&CK mapping, evidence identification, and incident response documentation.**



**These activities strengthen the incident investigation and documentation capabilities of the IBM QRadar SIEM Lab.**



**## 10. Next Steps**



**- Review correlation engine results.**

**- Validate generated alerts.**

**- Improve investigation procedures.**

**- Complete final project documentation and validation.**


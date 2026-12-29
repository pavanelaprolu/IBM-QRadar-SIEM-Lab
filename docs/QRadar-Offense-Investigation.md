

**# IBM QRadar – Offense Investigation**



**## 1. Introduction**



**An offense in IBM QRadar represents potentially suspicious activity identified through event correlation and offense processing.**



**SOC analysts investigate offenses to determine whether security incidents require further action.**



**## 2. Investigation Scenario**



**Scenario: Suspected Brute-Force Login Activity**



**A simulated security dataset contains multiple failed authentication attempts against an administrator account from the same source IP address, followed by a successful login.**



**## 3. Investigation Indicators**



**- Repeated failed authentication attempts.**

**- Multiple events from a single source IP.**

**- Targeting of an administrator account.**

**- Successful authentication following repeated failures.**



**## 4. Investigation Process**



**1. Identify suspicious authentication events.**

**2. Review event timestamps.**

**3. Identify the source IP address.**

**4. Identify the targeted username.**

**5. Review the destination system.**

**6. Check for successful login activity.**

**7. Assess the potential security impact.**

**8. Document investigation findings.**



**## 5. Important Investigation Fields**



**- Event ID**

**- Timestamp**

**- Username**

**- Source IP**

**- Destination IP**

**- Event Name**

**- Severity**

**- Action**



**## 6. Analyst Recommendations**



**- Verify whether the successful login was authorized.**

**- Review the account's recent authentication history.**

**- Investigate the source IP using approved threat intelligence sources.**

**- Review account activity for unauthorized changes.**

**- Follow organizational incident response procedures.**



**## 7. Conclusion**



**Repeated failed authentication attempts followed by a successful login can indicate a possible brute-force attack or compromised credentials.**



**Further investigation is necessary before confirming an actual security incident.**



**Note: This is an educational investigation scenario using simulated events. No live QRadar offense was generated.**




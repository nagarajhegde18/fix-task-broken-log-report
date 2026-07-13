\# Log Report Task



Parse the provided Apache-style access log file and generate a JSON summary report.



\## Input



The input file is located at:



`/app/access.log`



The file contains Apache-style access log entries. Each entry includes a client IP address and a requested URL path.



\## Output



Create the output file:



`/app/out.json`



The output must be a valid JSON object containing exactly these summary fields:



\- `total\_requests`: The total number of log entries processed.

\- `unique\_ips`: The number of unique client IP addresses found in the log.

\- `top\_path`: The URL path that appears most frequently in the log.



\## Success Criteria



A successful solution must:



1\. Create `/app/out.json`.

2\. Write valid JSON data to `/app/out.json`.

3\. Include the correct values:

&#x20;  - `total\_requests` must be `5`.

&#x20;  - `unique\_ips` must be `3`.

&#x20;  - `top\_path` must be `/index.html`.



The generated report must be based on parsing `/app/access.log`.


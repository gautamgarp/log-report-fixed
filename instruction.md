Read the Apache-style access log at /app/access.log and generate a JSON summary report.

Success criteria:

1. Read the input file at /app/access.log.
2. Save the output as valid JSON to /app/report.json.
3. Include the fields:
   - total_requests
   - unique_ips
   - top_path
4. total_requests must equal the total number of log entries.
5. unique_ips must equal the number of distinct client IP addresses.
6. top_path must be the most frequently requested path.
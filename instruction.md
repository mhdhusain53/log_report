# Log Report Task

There is an Apache-style access log available in your workspace at `/app/access.log`.

Analyze this traffic log data and save a summary report JSON file precisely to `/app/report.json`.

### Success Criteria:
1. The file `/app/report.json` must exist and contain valid JSON formatting.
2. The JSON must contain a key named `"total_requests"` mapping to an integer representing the total count of log entries parsed.
3. The JSON must contain a key named `"unique_ips"` mapping to an integer representing the absolute count of unique client IP addresses found in the log.
4. The JSON must contain a key named `"top_path"` mapping to a string representing the most frequently requested HTTP clean path (e.g., `/index.html`).

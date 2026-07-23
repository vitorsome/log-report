There's an access log at /app/access.log from a small web server. Take a look at
the traffic and write up a short summary — how many requests came in, how many
distinct clients hit the server, and which page got the most traffic.

Save your summary as JSON to /app/report.json. Success means:

1. /app/report.json exists and contains valid JSON.
2. It has a "total_requests" key equal to the total number of request lines in the log.
3. It has a "unique_ips" key equal to the number of distinct client IP addresses in the log.
4. It has a "top_path" key equal to the single most frequently requested path in the log.

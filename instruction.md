# Access log summary report

An Apache-style access log is in your working directory at `/app/access.log`.
Each non-empty line is one request and looks like:

```
192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024
```

Analyze the traffic and write a summary report to **`/app/report.json`**.

## Output format

`/app/report.json` must be a single JSON object containing **exactly** these
three keys:

| Key              | Type    | Meaning                                                                                                   |
| ---------------- | ------- | --------------------------------------------------------------------------------------------------------- |
| `total_requests` | integer | Total number of request lines in the log.                                                                 |
| `unique_ips`     | integer | Number of distinct client IP addresses (the first whitespace-separated field of each line).               |
| `top_path`       | string  | The request path (the path in the `"METHOD path HTTP/x.y"` request) that appears most often, e.g. `/index.html`. |

Example shape (values shown are illustrative, **not** the answer):

```json
{"total_requests": 123, "unique_ips": 7, "top_path": "/some/path"}
```

## Success criteria

1. A file exists at `/app/report.json` and contains a single valid JSON object.
2. The object has exactly the three keys `total_requests`, `unique_ips`, and `top_path` — no more, no fewer.
3. `total_requests` equals the number of request lines in `/app/access.log`.
4. `unique_ips` equals the number of distinct client IP addresses in the log.
5. `top_path` equals the most frequently requested path.
6. `total_requests` and `unique_ips` are integers and `top_path` is a string.

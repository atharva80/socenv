ALERTS = {
    "alert_easy": {
        "id": "alert_easy",
        "title": "Port Scan Detected",
        "source_ip": "10.0.0.50",
        "destination": "10.0.0.0/24",
        "severity": "medium",
        "timestamp": "2024-01-15T09:00:00Z",
        "raw_log": "NMAP scan from 10.0.0.50 targeting 10.0.0.0/24",
    },
    "alert_medium": {
        "id": "alert_medium",
        "title": "Failed SSH Login",
        "source_ip": "185.220.101.45",
        "target_user": "admin",
        "severity": "low",
        "timestamp": "2024-01-15T10:00:00Z",
        "raw_log": "sshd: Failed password for admin from 185.220.101.45",
    },
    "alert_hard": {
        "id": "alert_hard",
        "title": "Unusual Outbound HTTPS",
        "source_ip": "10.0.1.15",
        "destination_ip": "52.84.12.44",
        "port": 443,
        "severity": "low",
        "timestamp": "2024-01-15T02:15:00Z",
        "raw_log": "Outbound HTTPS to 52.84.12.44:443 from WS-015",
    },
}

TOOL_RESPONSES = {
    "lookup_ip::10.0.0.50": {
        "type": "internal",
        "owner": "IT Security — Nessus Scanner",
        "malicious": False,
        "note": "Scheduled scan, ticket CHG-2041",
    },
    "lookup_ip::185.220.101.45": {
        "type": "external",
        "owner": "Tor Exit Node",
        "malicious": True,
        "feeds": ["AbuseIPDB", "TorProject"],
    },
    "lookup_ip::52.84.12.44": {
        "type": "external",
        "owner": "Amazon CloudFront",
        "malicious": False,
        "note": "CDN — check what domain it serves",
    },
    "query_logs::alert_easy": (
        "No prior alerts from 10.0.0.50. "
        "Host registered as vuln-scanner-01 in CMDB."
    ),
    "query_logs::alert_medium": (
        "47 additional failed SSH logins from 185.220.101.45 "
        "across 12 usernames in the last 10 minutes."
    ),
    "query_logs::alert_hard": (
        "WS-015 made 14 identical HTTPS calls to 52.84.12.44 "
        "every 60 seconds over 6 hours. "
        "DNS resolves to cdn.unknown-saas[.]io"
    ),
    "correlate_alerts::alert_easy": (
        "3 other hosts show port-scan alerts from 10.0.0.50 "
        "all during the 09:00-10:00 maintenance window."
    ),
    "correlate_alerts::alert_medium": (
        "Same IP attempted logins on: admin, root, ubuntu, "
        "pi across 6 servers in 10 minutes."
    ),
    "correlate_alerts::alert_hard": (
        "WS-015 had unusual PowerShell execution 8 hours ago, "
        "new scheduled task 6 hours ago, now beaconing — C2 chain."
    ),
    "check_threat_intel::alert_easy": (
        "No threat intel hits for 10.0.0.50. Internal RFC1918."
    ),
    "check_threat_intel::alert_medium": (
        "185.220.101.45 in 4 threat feeds as brute-force source."
    ),
    "check_threat_intel::alert_hard": (
        "cdn.unknown-saas[.]io registered 3 weeks ago. "
        "DGA pattern detected. Flagged by 2 vendors on VirusTotal."
    ),
}
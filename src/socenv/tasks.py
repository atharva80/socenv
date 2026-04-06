def grade_easy(verdict, investigation_log, steps):
    correct   = verdict == "false_positive"
    did_lookup = any(a["action"] == "lookup_ip" for a in investigation_log)
    score = 0.0
    if correct:    score += 0.6
    if did_lookup: score += 0.3
    if steps <= 3: score += 0.1
    msg = "✅ Correct! Internal Nessus scanner." if correct else "❌ Wrong. It was your own scanner."
    return round(score, 2), True, msg


def grade_medium(verdict, investigation_log, steps):
    correct       = verdict == "true_positive"
    queried       = any(a["action"] == "query_logs"       for a in investigation_log)
    correlated    = any(a["action"] == "correlate_alerts" for a in investigation_log)
    checked_intel = any(a["action"] == "check_threat_intel" for a in investigation_log)
    score = 0.0
    if correct:        score += 0.5
    if queried:        score += 0.2
    if correlated:     score += 0.15
    if checked_intel:  score += 0.1
    if steps <= 5:     score += 0.05
    msg = "✅ Brute-force campaign confirmed." if correct else "❌ Wrong. Query logs to see 47 more attempts."
    return round(score, 2), True, msg


def grade_hard(verdict, investigation_log, steps):
    correct       = verdict == "true_positive"
    queried       = any(a["action"] == "query_logs"         for a in investigation_log)
    correlated    = any(a["action"] == "correlate_alerts"   for a in investigation_log)
    checked_intel = any(a["action"] == "check_threat_intel" for a in investigation_log)
    looked_up_ip  = any(a["action"] == "lookup_ip"          for a in investigation_log)
    score = 0.0
    if correct:        score += 0.4
    if queried:        score += 0.2
    if correlated:     score += 0.2
    if checked_intel:  score += 0.1
    if looked_up_ip:   score += 0.05
    if steps <= 7:     score += 0.05
    msg = "✅ APT C2 chain confirmed." if correct else "❌ Wrong. Correlate PS exec + scheduled task + beacon."
    return round(score, 2), True, msg


TASKS = {
    "task_easy": {
        "alert_id": "alert_easy",
        "grader": grade_easy,
        "difficulty": "easy",
        "description": "Port scan from internal vulnerability scanner.",
    },
    "task_medium": {
        "alert_id": "alert_medium",
        "grader": grade_medium,
        "difficulty": "medium",
        "description": "Failed login that is part of a brute-force campaign.",
    },
    "task_hard": {
        "alert_id": "alert_hard",
        "grader": grade_hard,
        "difficulty": "hard",
        "description": "APT C2 beaconing hidden in low-severity outbound traffic.",
    },
}
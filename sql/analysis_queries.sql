-- COGNISTREAM SQL ANALYSIS

-- 1. Total developer sessions
SELECT COUNT(*) AS total_sessions
FROM developer_activity;

-- 2. Total coding hours
SELECT ROUND(SUM(duration_minutes) / 60.0, 2) AS total_coding_hours
FROM developer_activity;

-- 3. Average session duration
SELECT ROUND(AVG(duration_minutes), 2) AS avg_session_minutes
FROM developer_activity;

-- 4. Developer-wise coding hours
SELECT
    developer_id,
    ROUND(SUM(duration_minutes) / 60.0, 2) AS coding_hours
FROM developer_activity
GROUP BY developer_id
ORDER BY coding_hours DESC;

-- 5. Developer-wise interruptions
SELECT
    developer_id,
    SUM(interruptions) AS total_interruptions
FROM developer_activity
GROUP BY developer_id
ORDER BY total_interruptions DESC;

-- 6. Developer-wise commits
SELECT
    developer_id,
    SUM(commits) AS total_commits
FROM developer_activity
GROUP BY developer_id
ORDER BY total_commits DESC;

-- 7. Slack notifications and interruptions
SELECT
    developer_id,
    SUM(slack_notifications) AS total_notifications,
    SUM(interruptions) AS total_interruptions
FROM developer_activity
GROUP BY developer_id;
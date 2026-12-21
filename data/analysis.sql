
-- Community Health Performance Analysis

-- 1. View all records
SELECT *
FROM community_health_data;

-- 2. Total outreach
SELECT SUM(Outreach) AS Total_Outreach
FROM community_health_data;

-- 3. Total new clients
SELECT SUM(New_Clients) AS Total_New_Clients
FROM community_health_data;

-- 4. Monthly referral completion
SELECT
    Month,
    Referrals,
    Completed_Referrals,
    Referral_Completion_Rate
FROM community_health_data;

-- 5. Identify referral trends
SELECT
    Month,
    Referral_Completion_Rate,
    Primary_Care_Connection_Rate
FROM community_health_data
ORDER BY
    CASE Month
        WHEN 'October' THEN 1
        WHEN 'November' THEN 2
        WHEN 'December' THEN 3
    END;

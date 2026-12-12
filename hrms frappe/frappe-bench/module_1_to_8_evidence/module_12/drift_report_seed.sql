SELECT
    iv.name AS interview,
    iv.job_applicant,
    iv.status AS interview_status,
    iv.average_rating AS interview_avg_rating,
    ja.status AS applicant_status,
    COUNT(fb.name) AS feedback_count,
    ROUND(AVG(fb.average_rating), 4) AS mean_fb_rating,
    ROUND(COALESCE(iv.average_rating, 0) - COALESCE(AVG(fb.average_rating), 0), 4) AS rating_drift
FROM `tabInterview` iv
LEFT JOIN `tabJob Applicant` ja ON ja.name = iv.job_applicant
LEFT JOIN `tabInterview Feedback` fb ON fb.interview = iv.name AND fb.docstatus < 2
GROUP BY iv.name, iv.job_applicant, iv.status, iv.average_rating, ja.status
ORDER BY iv.creation DESC;

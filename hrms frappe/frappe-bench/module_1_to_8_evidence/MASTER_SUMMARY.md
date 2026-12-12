# Modules 1 to 8 Evidence Index

- **Workspace Bench:** `/workspaces/email-repiler/hrms frappe/frappe-bench`
- **Site:** `site1.local`
- **Folders:** `module_01` through `module_08` under `module_1_to_8_evidence/`

## Module Status
- **Module 01–07:** Folders created under `module_1_to_8_evidence/`. Add module-specific scripts, logs, or notes into their respective `module_0X/` folder.
- **Module 08 (HRMS Permissions & API Access Controls):**
  - Verified `Job Applicant` and `Job Offer` DocTypes in `site1.local`.
  - Verified `recruiter_test@example.com` (`GET /api/resource/Job%20Applicant` -> `200`, read permission `True`).
  - Verified `interviewer_test@example.com` `Job Offer` create permission `False`.
  - Saved schema & permission evidence under `module_08/`.

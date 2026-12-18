### Cynaris Interview Tracking

Interview Status Tracking module for Cynaris Solutions internship

### Installation

You can install this app using the [bench](https://github.com/frappe/bench) CLI:

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app $URL_OF_THIS_REPO --branch develop
bench install-app cynaris_interview_tracking
```

### Contributing

This app uses `pre-commit` for code formatting and linting. Please [install pre-commit](https://pre-commit.com/#installation) and enable it for this repository:

```bash
cd apps/cynaris_interview_tracking
pre-commit install
```

Pre-commit is configured to use the following tools for checking and formatting your code:

- ruff
- eslint
- prettier
- pyupgrade

### CI

This app can use GitHub Actions for CI. The following workflows are configured:

- CI: Installs this app and runs unit tests on every push to `develop` branch.
- Linters: Runs [Frappe Semgrep Rules](https://github.com/frappe/semgrep-rules) and [pip-audit](https://pypi.org/project/pip-audit/) on every pull request.


### License

mit

## Cynaris Interview Tracking

An Interview Status Tracking module built using the Frappe Framework for Cynaris Solutions.

### Features

- Custom interview pipeline stages for Job Applicants.
- API to update and validate applicant pipeline stages.
- Colored pipeline status badges in the Job Applicant list.
- Dashboard showing today's applicants grouped by pipeline stage.

### Pipeline Stages

- Screening
- Technical Round 1
- Technical Round 2
- HR Round
- Offered
- Rejected

### API Endpoints

**Update Pipeline Stage**

POST `/api/method/cynaris_interview_tracking.cynaris_interview_tracking.api.update_pipeline_stage`

Parameters: `applicant_id`, `stage`.

**Today's Pipeline Summary**

GET `/api/method/cynaris_interview_tracking.cynaris_interview_tracking.api.get_today_pipeline_summary`

### Dashboard

Visit `/interview_pipeline` on your Frappe site.


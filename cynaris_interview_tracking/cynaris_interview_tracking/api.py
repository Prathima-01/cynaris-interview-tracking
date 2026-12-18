import frappe
from frappe.utils import getdate, add_days, nowdate


VALID_PIPELINE_STAGES = [
    "Screening",
    "Technical Round 1",
    "Technical Round 2",
    "HR Round",
    "Offered",
    "Rejected",
]


@frappe.whitelist()
def update_pipeline_stage(applicant_id, stage):
    """Update the pipeline stage of a Job Applicant."""

    if stage not in VALID_PIPELINE_STAGES:
        frappe.throw(
            "Invalid pipeline stage. Please select a valid stage."
        )

    applicant = frappe.get_doc("Job Applicant", applicant_id)
    applicant.check_permission("write")

    applicant.custom_pipeline_stage = stage
    applicant.save()

    return {
        "message": "Pipeline stage updated successfully",
        "applicant_id": applicant.name,
        "pipeline_stage": applicant.custom_pipeline_stage,
    }


@frappe.whitelist()
def get_today_pipeline_summary():
    """Count applicants created today, grouped by pipeline stage."""

    today = getdate(nowdate())
    tomorrow = add_days(today, 1)

    results = frappe.db.sql(
        """
        SELECT
            COALESCE(NULLIF(custom_pipeline_stage, ''), 'Not Set') AS stage,
            COUNT(name) AS total
        FROM `tabJob Applicant`
        WHERE creation >= %s AND creation < %s
        GROUP BY custom_pipeline_stage
        ORDER BY stage
        """,
        (today, tomorrow),
        as_dict=True,
    )

    return results

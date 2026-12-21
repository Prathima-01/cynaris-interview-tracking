import frappe
from frappe import _
from frappe.utils import add_days, getdate, nowdate


VALID_PIPELINE_STAGES = [
    "Screening",
    "Technical Round 1",
    "Technical Round 2",
    "HR Round",
    "Offered",
    "Rejected",
]


@frappe.whitelist()
def update_pipeline_stage(applicant_id: str, stage: str):
    """Update the latest Interview pipeline stage for an applicant."""

    if stage not in VALID_PIPELINE_STAGES:
        frappe.throw(_("Invalid pipeline stage. Please select a valid stage."))

    if not frappe.db.exists("Job Applicant", applicant_id):
        frappe.throw(_("Job Applicant not found."))

    interviews = frappe.get_all(
        "Interview",
        filters={"job_applicant": applicant_id},
        fields=["name"],
        order_by="creation desc",
        limit=1,
    )

    if not interviews:
        frappe.throw(_("No Interview found for this Job Applicant."))

    interview = frappe.get_doc("Interview", interviews[0].name)
    interview.check_permission("write")
    interview.pipeline_stage = stage
    interview.save()

    applicant = frappe.get_doc("Job Applicant", applicant_id)
    applicant.check_permission("write")
    applicant.custom_pipeline_stage = stage
    applicant.save()

    return {
        "message": "Pipeline stage updated successfully",
        "applicant_id": applicant_id,
        "interview": interview.name,
        "pipeline_stage": interview.pipeline_stage,
    }


@frappe.whitelist()
def get_today_pipeline_summary():
    """Count applicants per pipeline stage for today's interviews."""

    today = getdate(nowdate())
    tomorrow = add_days(today, 1)

    results = frappe.db.sql(
        """
        SELECT
            COALESCE(NULLIF(pipeline_stage, ''), 'Not Set') AS stage,
            COUNT(DISTINCT job_applicant) AS total
        FROM `tabInterview`
        WHERE creation >= %s AND creation < %s
        GROUP BY pipeline_stage
        ORDER BY stage
        """,
        (today, tomorrow),
        as_dict=True,
    )

    return results

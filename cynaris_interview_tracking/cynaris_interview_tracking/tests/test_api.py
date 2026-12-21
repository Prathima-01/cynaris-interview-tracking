from unittest.mock import patch

import frappe
from frappe.tests.utils import FrappeTestCase

from cynaris_interview_tracking.cynaris_interview_tracking.api import (
	VALID_PIPELINE_STAGES,
	get_today_pipeline_summary,
	update_pipeline_stage,
)


class TestInterviewPipelineAPI(FrappeTestCase):
	def test_valid_pipeline_stages(self):
		self.assertEqual(len(VALID_PIPELINE_STAGES), 6)
		self.assertIn("Screening", VALID_PIPELINE_STAGES)
		self.assertIn("HR Round", VALID_PIPELINE_STAGES)
		self.assertIn("Offered", VALID_PIPELINE_STAGES)
		self.assertIn("Rejected", VALID_PIPELINE_STAGES)

	def test_invalid_pipeline_stage(self):
		with self.assertRaises(frappe.ValidationError):
			update_pipeline_stage(
				"test.applicant@example.com",
				"Invalid Stage",
			)

	def test_today_pipeline_summary_returns_list(self):
		with (
			patch(
				"cynaris_interview_tracking.cynaris_interview_tracking.api.nowdate",
				return_value="2026-12-21",
			),
			patch("cynaris_interview_tracking.cynaris_interview_tracking.api.frappe.db.sql") as mock_sql,
		):
			mock_sql.return_value = [
				{"stage": "Screening", "total": 2},
				{"stage": "HR Round", "total": 1},
			]

			result = get_today_pipeline_summary()

			self.assertIsInstance(result, list)
			self.assertEqual(len(result), 2)
			self.assertEqual(result[0]["stage"], "Screening")
			self.assertEqual(result[0]["total"], 2)
			mock_sql.assert_called_once()

frappe.listview_settings["Job Applicant"] = {
    add_fields: ["custom_pipeline_stage"],

    formatters: {
        custom_pipeline_stage(value) {
            if (!value) {
                return `<span class="indicator-pill gray">Not Set</span>`;
            }

            const colors = {
                "Screening": "blue",
                "Technical Round 1": "orange",
                "Technical Round 2": "orange",
                "HR Round": "purple",
                "Offered": "green",
                "Rejected": "red"
            };

            const color = colors[value] || "gray";

            return `<span class="indicator-pill ${color}">
                ${frappe.utils.escape_html(value)}
            </span>`;
        }
    }
};

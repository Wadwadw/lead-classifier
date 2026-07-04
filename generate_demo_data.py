import random

FIRST_NAMES = ["Olena", "Mark", "Priya", "Tom", "Fatima", "Liam", "Nadia", "Chen", "Sara", "Igor"]
LAST_NAMES = ["Kovalenko", "Smith", "Patel", "Nguyen", "Garcia", "Muller", "Ivanov", "Wu", "Costa", "Park"]
COMPANY_WORDS = ["Bright", "North", "Prime", "Blue", "Summit", "Core", "Metro", "Swift", "Vertex", "Clear"]
COMPANY_SUFFIXES = ["Retail", "Health", "Finance Group", "Logistics", "Manufacturing", "EdTech",
                    "Software", "Hospitality", "Media", "Consulting"]
QUERY_TEMPLATES = [
    "We need to automate our {topic} process, can you help?",
    "Looking for a quote on {topic} integration, fairly urgent.",
    "Just exploring options for {topic} right now, no rush.",
    "Our current {topic} setup is broken and we need a fix ASAP.",
    "Can you build a custom {topic} dashboard for our team?",
]
TOPICS = ["invoicing", "CRM", "reporting", "inventory", "onboarding", "scheduling", "data sync", "billing"]


def generate_leads(n: int = 100) -> list[dict]:
    leads = []
    for _ in range(n):
        name = f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"
        company = f"{random.choice(COMPANY_WORDS)} {random.choice(COMPANY_SUFFIXES)}"
        query = random.choice(QUERY_TEMPLATES).format(topic=random.choice(TOPICS))
        leads.append({"Name": name, "Company": company, "Query": query})
    return leads


if __name__ == "__main__":
    from config import load_config
    from sheets_client import get_worksheet

    config = load_config()
    worksheet = get_worksheet(config.google_creds_path, config.sheet_id)
    leads = generate_leads(n=100)
    rows = [[lead["Name"], lead["Company"], lead["Query"], "", ""] for lead in leads]
    worksheet.append_rows(rows)
    print(f"Appended {len(rows)} demo leads to the sheet.")

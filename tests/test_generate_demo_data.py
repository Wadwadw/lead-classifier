from generate_demo_data import generate_leads


def test_generate_leads_returns_requested_count():
    leads = generate_leads(n=100)
    assert len(leads) == 100


def test_generate_leads_have_required_fields():
    leads = generate_leads(n=10)
    for lead in leads:
        assert set(lead.keys()) == {"Name", "Company", "Query"}
        assert lead["Name"]
        assert lead["Company"]
        assert lead["Query"]

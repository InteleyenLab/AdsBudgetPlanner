from ads_budget_planner import CampaignScenario

def test_estimates_campaign_outcomes():
    result = CampaignScenario(1_500_000, 2_500, 0.04, 18_000).estimate()
    assert result["clicks"] == 600
    assert result["leads"] == 24
    assert result["roas"] == 0.288

def test_zero_budget_is_safe():
    assert CampaignScenario(0, 2_500, 0.04, 18_000).estimate()["roas"] == 0
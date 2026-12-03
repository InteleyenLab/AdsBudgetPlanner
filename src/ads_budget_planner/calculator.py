from dataclasses import dataclass

@dataclass(frozen=True)
class CampaignScenario:
    budget: float
    cpc: float
    lead_rate: float
    lead_value: float

    def estimate(self) -> dict[str, float]:
        if min(self.budget, self.cpc, self.lead_rate, self.lead_value) < 0:
            raise ValueError("Scenario values cannot be negative")
        clicks = int(self.budget / self.cpc) if self.cpc else 0
        leads = int(clicks * self.lead_rate)
        value = leads * self.lead_value
        return {"clicks": clicks, "leads": leads, "cpl": self.budget / leads if leads else 0, "value": value, "roas": value / self.budget if self.budget else 0}
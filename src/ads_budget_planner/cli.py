import argparse
from .calculator import CampaignScenario

def main() -> None:
    p = argparse.ArgumentParser(description="Estimate paid media campaign outcomes")
    p.add_argument("--budget", type=float, required=True)
    p.add_argument("--cpc", type=float, required=True)
    p.add_argument("--lead-rate", type=float, required=True, help="Rate as decimal, e.g. 0.04")
    p.add_argument("--lead-value", type=float, required=True)
    args = p.parse_args()
    print(CampaignScenario(args.budget, args.cpc, args.lead_rate, args.lead_value).estimate())

if __name__ == "__main__":
    main()
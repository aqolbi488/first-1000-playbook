import os

PLAN = """Today: list 60 dentists, salons and plumbers nearby with no online booking; your agent finds them, reads reviews, builds a demo booking page per trade in 2 hours.
Offer: booking page + missed-call text-back + review-reply drafts, live in 24h, $249 flat. Startup $0: free hosting, your phone, agent you already have.
Days 2-5: walk in/DM 15 owners daily, showing their demo on your phone; agent writes each pitch and follow-up. Expect 55 noes: need 5 yeses from 60.
Pay: $125 upfront by instant transfer, $124 on delivery same day. No invoices, no 30-day wait, so cash lands inside the week.
Agent researches, builds each page, writes texts/replies, tests bookings; you sell and collect. Days 6-7: deliver last pages, collect balances.
Math: 5 x $249 = $1,245, minus ~$45 texting/hosting = $1,200 by day 7. If one balance slips: 4 x $249 + $125 deposit - $45 = $1,076."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN)

if __name__ == "__main__":
    main()

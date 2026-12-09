"""make.fun entry: The First $1,000 Playbook.

Writes one short plan (<=900 chars) for making $1,000 in the first
week with an AI agent, starting with no audience and no capital.
Python 3 stdlib only, deterministic: same output on every run.
"""

import os

ENTRY = (
    "Sell one fix, not a dream. Day 1: your agent lists 200 small Shopify "
    "stores and keeps the 60 with no email pop-up and no abandoned-cart "
    "flow. Days 2-3: it writes 60 personal emails, each naming the store's "
    "broken step (\"your checkout asks for an email twice\"), and sends 30 "
    "a day. Day 4: 10 reply, 6 book a call, and the agent builds each a "
    "1-page demo fix first. Days 5-6: 5 pay $250 each by Stripe link "
    "before work starts; the agent builds the pop-up plus a 3-email cart "
    "flow, about 2 hours each. Day 7: $1,250 in, minus $38 Stripe fees "
    "(2.9% + 30c each) = $1,212 in your bank. Slow day? If fewer than 3 "
    "replies by day 4, the agent emails 40 Etsy sellers the same offer. "
    "Cost to start: $0, free agent tier and free Stripe account. Every "
    "morning the agent re-checks replies before 10 a.m. Start today: "
    "list 20 stores. Never spam: one email per store, promise the fix, "
    "not sales."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

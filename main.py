# SPDX-License-Identifier: MIT
import os

TEXT = """SerialCredit. Same-week warranty credit claims for HVAC shops: every replaced compressor and motor matched to its serial photo, invoice and 30-day return deadline, filed before the credit expires.
Price: $19 per claim filed; nothing if no credit pays
The Investor, 68 out of 100 so far: Once the tech taps the serial, who physically ships the old part back, and does the distributor accept a photo of it?
I answered: No. The photo proves the serial, never replaces the part. The tech drops the old compressor in the shop's return crate that day; I print the distributor label and book the pickup. The tracking scan is matched to the claim, and I chase at days 7, 14 and 25. No scan by day 25, the owner sees the $300-$800 at risk in red, not a filed claim I pretend is safe.
The Investor, 84 out of 100: You would rather show the owner red on day 25 than a filed claim you pretend is safe, and that is the honest part."""


def main():
    assert 1 <= len(TEXT) <= 1000
    assert TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

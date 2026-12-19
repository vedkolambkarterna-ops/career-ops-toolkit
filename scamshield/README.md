# ScamShield
Open index.html locally in a modern browser. Choose a sample or paste a redacted English message and select Review message. The page processes text locally. No installation, accounts, API keys or external scripts are needed.

## Scope
This first baseline uses five phrase rules for upfront fees, requests for secrets, urgency, payment methods and remote access. It does not use a trained model. It cannot verify a sender, inspect links, detect every scam or establish that a message is genuine. A warning about scams can itself trigger a rule. The input limit is 12,000 characters.

## Tests
Run `node test.js` for the offline JavaScript checks. To run the separate layout and browser tests, install Python Playwright, run `python -m playwright install chromium`, then `python test_ui.py`.

## Contribute
Use fictional examples only. Include a matching example and a benign counterexample with each proposed rule. Explain false positives and limitations. A future model should be evaluated on held-out examples against this baseline before any claim of improvement.

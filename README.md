# Phishing Email Analyser

A Python script that gives an email a risk score and explains why.

## What it checks
- Reply-To domain different from the sender's (30 points)
- Pressure words such as "urgent" or "password" (up to 20 points)
- Links that use a raw IP address (40 points)

## How to run
    python analyzer.py test.eml

## Results
![Screenshot 1](screensho1.png.png)
![Screenshot 2](screenshot2.png.png)
![Screenshot 3](screenshot3.png.png)

## Limitations
It matches words without understanding context, so harmless emails
can be flagged (false positives). It can also miss real phishing.

## What I learned

- How to read an email file in Python and check its sender, reply address and body.
- Keyword checks don't understand context, so a harmless email mentioning
  "password" can be flagged (a false positive).
- Making rules less strict can let real phishing slip through, so scoring needs balance.

## Next steps
Check SPF, DKIM and DMARC results, and detect lookalike domains.

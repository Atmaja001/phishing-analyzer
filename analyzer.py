import re, sys
from email import policy
from email.parser import BytesParser
from email.utils import parseaddr

URGENT = ["urgent", "immediately", "verify", "suspended", "password"]

def domain(header):
    return parseaddr(str(header or ""))[1].rpartition("@")[2].lower()

with open(sys.argv[1], "rb") as f:
    msg = BytesParser(policy=policy.default).parse(f)

part = msg.get_body(preferencelist=("plain", "html"))
body = part.get_content() if part else ""
text = (str(msg["Subject"] or "") + " " + body).lower()
score, reasons = 0, []

def flag(points, why):
    global score
    score += points
    reasons.append(why)

if msg["Reply-To"] and domain(msg["Reply-To"]) != domain(msg["From"]):
    flag(30, "Reply-To domain differs from sender")

words = [w for w in URGENT if w in text]
if words:
    flag(20, "Pressure words: " + ", ".join(words))

if re.search(r"https?://\d{1,3}(\.\d{1,3}){3}", body):
    flag(40, "Link uses a raw IP address")

print(f"Risk score: {score}/90")
for r in reasons:
    print(" -", r)
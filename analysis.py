"""Track evidence gaps in a fictional private-company screening."""
evidence = {
    "Revenue contracts": "verified",
    "Cohort retention": "pending",
    "Gross margin": "pending",
    "Cash runway": "verified",
    "Ownership and preferences": "pending",
}
allowed = {"verified", "pending", "inconsistent"}
if any(status not in allowed for status in evidence.values()):
    raise ValueError("Use verified, pending, or inconsistent")
for item, status in evidence.items():
    print(f"{item}: {status}")
gaps = [item for item, status in evidence.items() if status != "verified"]
print("Open questions:", ", ".join(gaps) if gaps else "none")
print("Decision:", "defer for evidence review" if gaps else "continue to valuation review")

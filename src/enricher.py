import re

def normalize_company_name(name: str) -> str:
    if not name:
        return ""
    # Strip common German company suffixes
    name = re.sub(r'\b(GmbH|AG|UG|Co\. KG|KG|GbR)\b', '', name, flags=re.IGNORECASE)
    # Clean up any leftover trailing commas, hyphens, or spaces
    name = re.sub(r'[,\-]\s*$', '', name).strip()
    return name

def is_valid_email(email: str) -> bool:
    if not email:
        return False
    # Simple email regex
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(pattern, email))

def classify_industry(description: str, current_industry: str = "") -> str:
    if current_industry:
        return current_industry

    desc = description.lower()

    if 'software' in desc or 'it ' in desc or 'tech' in desc:
        return "IT & Software"
    elif 'marketing' in desc or 'seo' in desc or 'ads' in desc:
        return "Marketing"
    elif 'consulting' in desc or 'advising' in desc:
        return "Consulting"
    elif 'health' in desc or 'bio' in desc or 'medical' in desc:
        return "Healthcare"
    elif 'finance' in desc or 'bank' in desc or 'fintech' in desc:
        return "Financial Services"

    return "Other"

def enrich_leads(leads: list[dict]) -> list[dict]:
    for lead in leads:
        lead['company_name'] = normalize_company_name(lead.get('company_name', ''))

        # Validating email - if invalid, we might want to flag or clear it, for now we clear it if strictly enforcing
        if not is_valid_email(lead.get('email', '')):
            lead['email'] = ""

        # Classifying industry if missing
        # In a real scenario, we might use a broader description. Here we use 'industry' or 'company_name' to guess
        if not lead.get('industry'):
            lead['industry'] = classify_industry(lead.get('company_name', ''))

    return leads

import urllib.parse

def normalize_domain(url: str) -> str:
    if not url:
        return ""

    # Prepend schema if missing to parse correctly
    if not url.startswith('http://') and not url.startswith('https://'):
        url = 'http://' + url

    parsed = urllib.parse.urlparse(url)
    domain = parsed.netloc.lower()
    if domain.startswith('www.'):
        domain = domain[4:]
    return domain

def deduplicate(leads: list[dict]) -> tuple[list[dict], int]:
    unique_leads = []
    seen_emails = set()
    seen_domains = set()

    duplicate_count = 0

    for lead in leads:
        email = lead.get('email', '').strip().lower()
        website = lead.get('website', '').strip()
        domain = normalize_domain(website)

        is_duplicate = False
        if email and email in seen_emails:
            is_duplicate = True
        elif domain and domain in seen_domains:
            is_duplicate = True

        if is_duplicate:
            duplicate_count += 1
        else:
            if email:
                seen_emails.add(email)
            if domain:
                seen_domains.add(domain)
            unique_leads.append(lead)

    return unique_leads, duplicate_count

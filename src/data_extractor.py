from bs4 import BeautifulSoup
import re

def extract_leads(html: str, source_url: str = "") -> list[dict]:
    soup = BeautifulSoup(html, 'lxml')
    leads = []

    # Example logic matching our mock files.
    # In a real app this would be more robust or configured.
    for card in soup.find_all(class_='company-card'):
        name_el = card.find(class_='name')
        website_el = card.find(class_='website')
        email_el = card.find(class_='email')
        phone_el = card.find(class_='phone')
        address_el = card.find(class_='address')
        industry_el = card.find(class_='industry')

        company_name = name_el.get_text(strip=True) if name_el else ""
        website = website_el['href'] if website_el and website_el.has_attr('href') else (website_el.get_text(strip=True) if website_el else "")
        email = email_el.get_text(strip=True) if email_el else ""
        phone = phone_el.get_text(strip=True) if phone_el else ""
        address = address_el.get_text(strip=True) if address_el else ""
        industry = industry_el.get_text(strip=True) if industry_el else ""

        leads.append({
            "company_name": company_name,
            "website": website,
            "email": email,
            "phone": phone,
            "address": address,
            "industry": industry,
            "source_url": source_url
        })

    return leads

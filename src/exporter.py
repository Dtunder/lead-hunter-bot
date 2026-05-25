import pandas as pd

def calculate_quality_score(lead: dict) -> int:
    score = 0
    fields_to_check = ['website', 'email', 'phone', 'address', 'industry']
    for field in fields_to_check:
        if lead.get(field, '').strip():
            score += 20
    return min(score, 100)

def prepare_dataframe(leads: list[dict]) -> pd.DataFrame:
    # Add quality score
    for lead in leads:
        lead['quality_score'] = calculate_quality_score(lead)

    df = pd.DataFrame(leads)

    # Define column order
    cols = ['company_name', 'website', 'email', 'phone', 'address', 'industry', 'quality_score', 'source_url']

    # Ensure all columns exist even if empty
    for col in cols:
        if col not in df.columns:
            df[col] = ''

    return df[cols]

def to_csv(leads: list[dict], output_path: str) -> str:
    df = prepare_dataframe(leads)
    df.to_csv(output_path, index=False)
    return output_path

def to_excel(leads: list[dict], output_path: str) -> str:
    df = prepare_dataframe(leads)
    df.to_excel(output_path, index=False, engine='openpyxl')
    return output_path

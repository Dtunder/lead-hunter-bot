import os
import pytest
from src.data_extractor import extract_leads

def read_mock(filename: str) -> str:
    path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'mock_pages', filename)
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def test_extract_leads_page1():
    html = read_mock('page1.html')
    leads = extract_leads(html, 'http://test.com/page1')
    assert len(leads) >= 5
    assert leads[0]['company_name'] == 'Tech Solutions GmbH'
    assert leads[0]['email'] == 'info@techsolutions.com'
    assert leads[0]['website'] == 'https://techsolutions.com'

def test_extract_leads_page2():
    html = read_mock('page2.html')
    leads = extract_leads(html, 'http://test.com/page2')
    assert len(leads) >= 5
    assert leads[1]['company_name'] == 'BioHealth UG'
    assert leads[1]['phone'] == '+49 444 555666'
    assert leads[1]['industry'] == 'Healthcare'

def test_extract_leads_page3():
    html = read_mock('page3.html')
    leads = extract_leads(html, 'http://test.com/page3')
    assert len(leads) >= 5
    assert leads[-1]['company_name'] == 'Travel Tours GmbH'
    assert leads[-1]['address'] == 'Nuremberg, Germany'

def test_extract_leads_empty():
    leads = extract_leads('<html><body>No data</body></html>', 'http://test.com/empty')
    assert len(leads) == 0

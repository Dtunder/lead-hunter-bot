import pytest
from src.deduplicator import deduplicate, normalize_domain

def test_normalize_domain():
    assert normalize_domain('https://www.google.com/path') == 'google.com'
    assert normalize_domain('http://techsolutions.com') == 'techsolutions.com'
    assert normalize_domain('techsolutions.com') == 'techsolutions.com'
    assert normalize_domain('www.example.co.uk') == 'example.co.uk'

def test_deduplicate_by_email():
    leads = [
        {"email": "info@test.com", "website": "https://test.com"},
        {"email": "INFO@test.com", "website": "https://other.com"},  # Case insensitive
        {"email": "unique@test.com", "website": "https://unique.com"}
    ]
    unique_leads, dup_count = deduplicate(leads)
    assert len(unique_leads) == 2
    assert dup_count == 1
    assert unique_leads[0]['email'] == 'info@test.com'

def test_deduplicate_by_domain():
    leads = [
        {"email": "a@test.com", "website": "https://company.com"},
        {"email": "b@other.com", "website": "http://www.company.com"}, # Domain duplicate
        {"email": "c@third.com", "website": "https://third.com"}
    ]
    unique_leads, dup_count = deduplicate(leads)
    assert len(unique_leads) == 2
    assert dup_count == 1

def test_deduplicate_mixed():
    leads = [
        {"email": "a@test.com", "website": "https://company.com"},
        {"email": "a@test.com", "website": "https://company2.com"}, # Email dup
        {"email": "b@other.com", "website": "https://company.com"}, # Domain dup with first lead
    ]
    unique_leads, dup_count = deduplicate(leads)
    assert len(unique_leads) == 1
    assert dup_count == 2

def test_deduplicate_empty():
    leads = [
        {"email": "", "website": ""},
        {"email": "", "website": ""}
    ]
    unique_leads, dup_count = deduplicate(leads)
    # Empty fields are ignored for deduplication purposes, so both should be kept
    assert len(unique_leads) == 2
    assert dup_count == 0

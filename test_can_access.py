import pytest
from can_access import get_accessible_pages

users = {
    "alice": {"admin", "editor"},
    "bob": {"viewer"},
    "charlie": {"guest"}
}

pages = {
    "dashboard": {"admin"},
    "reports": {"editor", "viewer"},
    "help": set(),  # unrestricted
    "settings": {"admin", "superuser"}
}

def test_user_not_found():
    assert get_accessible_pages("unknown", users, pages) == []

def test_unrestricted_pages():
    result = get_accessible_pages("bob", users, pages)
    assert "help" in result

def test_matching_roles():
    result = get_accessible_pages("alice", users, pages)
    assert set(result) == {"dashboard", "reports", "help"}

def test_no_matching_roles():
    result = get_accessible_pages("charlie", users, pages)
    assert result == ["help"]

def test_multiple_roles_overlap():
    result = get_accessible_pages("alice", users, pages)
    assert "settings" in result  # because alice has "admin"

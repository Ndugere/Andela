from typing import Dict, Set, List

def get_accessible_pages(user_name: str,
                         users: Dict[str, Set[str]],
                         pages: Dict[str, Set[str]]) -> List[str]:
    """
    Return a list of pages accessible to a given user.

    users: dict mapping user_name -> set of roles
    pages: dict mapping page_name -> set of required roles
    """
    if user_name not in users:
        return []

    user_roles = set(users[user_name])
    accessible_pages = []

    for page_name, required_roles in pages.items():
        if not required_roles or user_roles.intersection(required_roles):
            accessible_pages.append(page_name)

    return accessible_pages

import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../../src")))

try:
    from src.api.users import create_user, get_user  # noqa: E402
except ImportError:
    from api.users import create_user, get_user  # noqa: E402


def test_user_flow():
    create_user("u1", "Bob", "bob@example.com")
    user = get_user("u1")
    assert user["name"] == "Bob"
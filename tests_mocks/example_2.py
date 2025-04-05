'''
Mocking a Database Call
'''

class Database:
    def fetch_user(self, user_id):
        # Imagine this queries Postgres
        pass

def get_username(db: Database, user_id: int) -> str:
    return db.fetch_user(user_id)["name"]


'''
Let’s mock the database in the test:
'''
from unittest.mock import MagicMock

def test_get_username():
    fake_db = MagicMock()
    fake_db.fetch_user.return_value = {"name": "Alice"}

    result = get_username(fake_db, user_id=1)
    assert result == "Alice"

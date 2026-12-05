class UserService:
    def __init__(self, database):
        self.database = database

    def get_greeting(self, user_id):
        try:
            user = self.database.find_user(user_id)
        except ConnectionError:
            return "Service unavailable"

        if user is None:
            return "User not found"

        return f"Hello, {user['name']}"
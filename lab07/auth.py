class AuthService:
    def __init__(self):
        self.users = {"ada": "pass123", "bola": "secret456"}
        self.sessions = {}

    def login(self, username, password):
        if self.users.get(username) == password:
            token = f"token-{username}"
            self.sessions[token] = username
            return token
        return None

    def get_username(self, token):
        return self.sessions.get(token)
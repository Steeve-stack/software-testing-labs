class ProfileService:
    def __init__(self, auth_service):
        self.auth = auth_service
        self.profiles = {
            "ada": {"name": "Ada Obi", "email": "ada@example.com"},
            "bola": {"name": "Bola Ade", "email": "bola@example.com"},
        }

    def get_profile(self, token):
        username = self.auth.get_username(token)
        if username is None:
            return None
        return self.profiles.get(username)
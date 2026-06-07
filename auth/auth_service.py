class AuthService:
    def __init__(self):
        self.users = {}

    def register_user(self, username, password):
        if username in self.users:
            return False

        self.users[username] = password
        return True

    def login(self, username, password):
        return self.users.get(username) == password
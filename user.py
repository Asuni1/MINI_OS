# user.py

class UserManager:
    def __init__(self):
        self.users = {}
        self.current_user = None

    def create_user(self, username, password):
        if username in self.users:
            print("User already exists.")
        else:
            self.users[username] = password
            print(f"User '{username}' created successfully.")

    def login(self, username, password):
        if self.users.get(username) == password:
            self.current_user = username
            print(f"Login successful. Welcome, {username}!")
        else:
            print("Invalid credentials.")

    def logout(self):
        if self.current_user:
            print(f"User {self.current_user} logged out.")
            self.current_user = None
        else:
            print("No user currently logged in.")
            
    def is_authenticated(self):
        return self.current_user is not None

    def who_ami(self):
        """Shows the currently logged-in user."""
        if self.current_user:
            print(f"Current user: {self.current_user}")
        else:
            print("No user currently logged in.")
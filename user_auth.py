"""
Simple User Authentication class for demonstration purposes.
"""


class UserAuth:
    """A simple user authentication system for testing."""

    def __init__(self):
        """Initialize the authentication system."""
        # In a real application, this would connect to a database
        self.valid_users = {
            'testuser': 'password123',
            'admin': 'admin123',
            'demo': 'demo123'
        }
        self.current_user = None

    def navigate_to_login(self):
        """Simulate navigating to the login page."""
        self.current_user = None

    def login(self, username, password):
        """
        Attempt to log in with the provided credentials.

        Args:
            username: The username to log in with
            password: The password to log in with

        Returns:
            dict: A dictionary with 'success', 'welcome_message' or 'error_message'
        """
        # Check for empty credentials
        if not username or not password:
            return {
                'success': False,
                'error_message': 'Username and password are required'
            }

        # Check if user exists and password matches
        if username in self.valid_users and self.valid_users[username] == password:
            self.current_user = username
            return {
                'success': True,
                'welcome_message': f'Welcome, {username}!'
            }
        else:
            return {
                'success': False,
                'error_message': 'Invalid credentials'
            }

    def is_logged_in(self):
        """Check if a user is currently logged in."""
        return self.current_user is not None

    def logout(self):
        """Log out the current user."""
        self.current_user = None

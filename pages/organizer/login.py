"""Page object for Organizer Buddy's login page (/login)."""

from pages.organizer.base import BasePage
from elements import Button, Field, Link


class LoginPage(BasePage):
    """Page object for the login page."""

    # the Organizer Buddy logo above the form, a link to the home page (/)
    logo_link = Link(('xpath', '//a[img[@alt="Organizer Buddy"]]'))
    email_field = Field(('xpath', '//input[@name="email"]'))
    password_field = Field(('xpath', '//input[@name="password"]'))
    log_in_button = Button(('xpath', '//form//button[normalize-space()="Log in"]'))
    forgot_password_link = Link(('xpath', '//a[normalize-space()="Forgot password?"]'))
    create_one_link = Link(('xpath', '//a[normalize-space()="Create one"]'))

    # top-right theme button: its label flips between "Switch to dark mode" and "Switch to light mode"
    dark_mode_toggle_button = Button(('xpath', '//button[@aria-label="Switch to dark mode" or @aria-label="Switch to light mode"]'))

    def login(self, email, password):
        """Log in with the given email and password, and wait until the browser has left the login page."""
        self.email_field.send_keys(email)
        self.password_field.send_keys(password)
        self.log_in_button.click()
        # tests usually open the next page by URL, which would cut the login off if it hadn't finished
        self.email_field.wait_for_count(0)

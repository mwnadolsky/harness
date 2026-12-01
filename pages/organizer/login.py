"""Page object for Organizer Buddy's login page (/login)."""

from elements import BaseElement, Button, Link, Text


class Field(BaseElement):
    """A text input. Actions like send_keys() and clear() come from the Selenium element."""


class LoginPage:
    """Page object for the login page."""

    header_text = Text(('xpath', '//form//h1'))
    email_field = Field(('xpath', '//input[@name="email"]'))
    password_field = Field(('xpath', '//input[@name="password"]'))
    log_in_button = Button(('xpath', '//form//button[normalize-space()="Log in"]'))
    forgot_password_link = Link(('xpath', '//a[normalize-space()="Forgot password?"]'))
    create_one_link = Link(('xpath', '//a[normalize-space()="Create one"]'))

    # cookie consent banner: shown until one of these is clicked
    cookie_accept_button = Button(('xpath', '//button[normalize-space()="Accept"]'))
    cookie_decline_button = Button(('xpath', '//button[normalize-space()="Decline"]'))

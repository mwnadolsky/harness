"""Element objects shared by every page of Organizer Buddy."""

from elements import Button


class BasePage:
    """Base class for Organizer Buddy page objects."""

    # the cookie banner spans the bottom of the window and blocks clicks there, including on other pop-ups,
    # so dismiss it first; it comes back in every new browser
    cookie_decline_button = Button(('xpath', '//button[normalize-space()="Decline"]'))
    # the "Stay in the loop" notifications prompt, shown a couple of seconds after an app page loads
    notifications_not_now_button = Button(('xpath', '//div[p[normalize-space()="Stay in the loop"]]//button[normalize-space()="Not now"]'))

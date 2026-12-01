"""Page object for Organizer Buddy's Workspace settings page (/settings/workspace)."""

from pages.organizer.base import BasePage
from elements import Button, Combobox, Field, Text


class SettingsWorkspacePage(BasePage):
    """Page object for the Workspace settings page."""

    header_text = Text(('xpath', '//h2'))
    workspace_domain_text = Text(('xpath', '//h2/following-sibling::p'))

    # General: the inputs have no id or name, so each is found by its label's text
    workspace_name_field = Field(('xpath', '//label[span[normalize-space()="Workspace name"]]//input'))
    workspace_url_field = Field(('xpath', '//label[span[normalize-space()="Workspace URL"]]//input'))
    workspace_url_info_button = Button(('xpath', '//label[span[normalize-space()="Workspace URL"]]//button[@aria-label="More info"]'))
    auto_archive_combobox = Combobox(('xpath', '//label[span[normalize-space()="Auto-archive done after"]]//button[@role="combobox"]'))
    auto_archive_info_button = Button(('xpath', '//label[span[normalize-space()="Auto-archive done after"]]//button[@aria-label="More info"]'))
    currency_combobox = Combobox(('xpath', '//label[span[normalize-space()="Currency"]]//button[@role="combobox"]'))
    tax_field = Field(('xpath', '//label[span[normalize-space()="Tax % (invoices)"]]//input'))
    tax_info_button = Button(('xpath', '//label[span[normalize-space()="Tax % (invoices)"]]//button[@aria-label="More info"]'))
    hourly_rate_field = Field(('xpath', '//label[span[normalize-space()="Default hourly rate"]]//input'))
    hourly_rate_info_button = Button(('xpath', '//label[span[normalize-space()="Default hourly rate"]]//button[@aria-label="More info"]'))
    time_zone_text = Text(('xpath', '//p[starts-with(normalize-space(), "Current time zone:")]/span'))
    save_settings_button = Button(('xpath', '//button[normalize-space()="Save settings"]'))

    # Tags: one edit and one delete button per tag, so nth(i) of each is the same tag
    tag_edit_buttons = Button(('xpath', '//div[p[normalize-space()="Tags"]]//button[starts-with(@title, "Edit ")]'))
    tag_delete_buttons = Button(('xpath', '//div[p[normalize-space()="Tags"]]//button[@title="Delete tag"]'))
    new_tag_field = Field(('xpath', '//input[@placeholder="New tag…"]'))
    tag_color_buttons = Button(('xpath', '//div[p[normalize-space()="Tags"]]//form//button[@type="button"]'))
    add_tag_button = Button(('xpath', '//div[p[normalize-space()="Tags"]]//button[normalize-space()="Add"]'))

    # Board columns: core columns can't be deleted, so delete buttons don't line up with names or edit buttons
    column_name_texts = Text(('xpath', '//div[p[normalize-space()="Board columns"]]//li/span[2]'))
    column_edit_buttons = Button(('xpath', '//div[p[normalize-space()="Board columns"]]//li//button[starts-with(@title, "Edit ")]'))
    column_delete_buttons = Button(('xpath', '//div[p[normalize-space()="Board columns"]]//li//button[starts-with(@title, "Delete ")]'))
    new_column_field = Field(('xpath', '//input[@placeholder="New column…"]'))
    add_column_button = Button(('xpath', '//div[p[normalize-space()="Board columns"]]//button[normalize-space()="Add"]'))

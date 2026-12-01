from pages.organizer.login import LoginPage
from pages.organizer.settings_workspace import SettingsWorkspacePage

WORKSPACE_SETTINGS_URL = "https://test-organization.organizer.biz/settings/workspace"


def test_add_tag(credentials, driver):

    page = LoginPage()

    page.login(*credentials)
    driver.get(WORKSPACE_SETTINGS_URL)

    page = SettingsWorkspacePage()

    page.cookie_decline_button.click()
    page.notifications_not_now_button.click()

    assert page.header_text.text == "Workspace settings"
    # tags and columns load after the page itself, so wait for them before counting; Backlog is a core column, always first
    assert page.column_name_texts.nth(0).text == "Backlog"

    tags_before = page.tag_edit_buttons.count()

    page.new_tag_field.send_keys("Test Tag")
    page.add_tag_button.click()
    page.tag_edit_buttons.wait_for_count(tags_before + 1)

    tag_names = [tag.text for tag in page.tag_edit_buttons.all()]

    assert "Test Tag" in tag_names

    # remove the tag so the workspace's real data is left as it was
    page.tag_delete_buttons.nth(tag_names.index("Test Tag")).click()
    page.tag_edit_buttons.wait_for_count(tags_before)


def test_delete_tag(credentials, driver):

    page = LoginPage()

    page.login(*credentials)
    driver.get(WORKSPACE_SETTINGS_URL)

    page = SettingsWorkspacePage()

    page.cookie_decline_button.click()
    page.notifications_not_now_button.click()

    assert page.header_text.text == "Workspace settings"
    # tags and columns load after the page itself, so wait for them before counting; Backlog is a core column, always first
    assert page.column_name_texts.nth(0).text == "Backlog"

    tags_before = page.tag_edit_buttons.count()

    page.new_tag_field.send_keys("Test Tag")
    page.add_tag_button.click()
    page.tag_edit_buttons.wait_for_count(tags_before + 1)

    tag_names = [tag.text for tag in page.tag_edit_buttons.all()]

    # every tag has one edit and one delete button, so the same position is the same tag
    page.tag_delete_buttons.nth(tag_names.index("Test Tag")).click()
    page.tag_edit_buttons.wait_for_count(tags_before)

    assert "Test Tag" not in [tag.text for tag in page.tag_edit_buttons.all()]


def test_add_column(credentials, driver):

    page = LoginPage()

    page.login(*credentials)
    driver.get(WORKSPACE_SETTINGS_URL)

    page = SettingsWorkspacePage()

    page.cookie_decline_button.click()
    page.notifications_not_now_button.click()

    assert page.header_text.text == "Workspace settings"
    # tags and columns load after the page itself, so wait for them before counting; Backlog is a core column, always first
    assert page.column_name_texts.nth(0).text == "Backlog"

    columns_before = page.column_name_texts.count()

    page.new_column_field.send_keys("Test Column")
    page.add_column_button.click()
    page.column_name_texts.wait_for_count(columns_before + 1)

    assert "Test Column" in [column.text for column in page.column_name_texts.all()]

    # remove the column so the workspace's real data is left as it was
    delete_button = next(button for button in page.column_delete_buttons.all()
                         if button.get_attribute("title").startswith('Delete "Test Column"'))
    delete_button.click()
    page.column_name_texts.wait_for_count(columns_before)


def test_delete_column(credentials, driver):

    page = LoginPage()

    page.login(*credentials)
    driver.get(WORKSPACE_SETTINGS_URL)

    page = SettingsWorkspacePage()

    page.cookie_decline_button.click()
    page.notifications_not_now_button.click()

    assert page.header_text.text == "Workspace settings"
    # tags and columns load after the page itself, so wait for them before counting; Backlog is a core column, always first
    assert page.column_name_texts.nth(0).text == "Backlog"

    columns_before = page.column_name_texts.count()

    page.new_column_field.send_keys("Test Column")
    page.add_column_button.click()
    page.column_name_texts.wait_for_count(columns_before + 1)

    # core columns have no delete button, so find this column's by its title rather than its position
    delete_button = next(button for button in page.column_delete_buttons.all()
                         if button.get_attribute("title").startswith('Delete "Test Column"'))
    delete_button.click()
    page.column_name_texts.wait_for_count(columns_before)

    assert "Test Column" not in [column.text for column in page.column_name_texts.all()]

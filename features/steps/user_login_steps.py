from behave import given, when, then
from user_auth import UserAuth


@given('I am on the login page')
def step_given_login_page(context):
    """Initialize the login page context."""
    context.auth = UserAuth()
    context.auth.navigate_to_login()


@when('I enter username "{username}" and password "{password}"')
def step_when_enter_credentials(context, username, password):
    """Enter username and password."""
    context.username = username
    context.password = password


@when('I click the login button')
def step_when_click_login(context):
    """Attempt to log in."""
    context.login_result = context.auth.login(context.username, context.password)


@then('I should be logged in successfully')
def step_then_login_success(context):
    """Verify successful login."""
    assert context.login_result['success'] is True, \
        f"Login failed: {context.login_result.get('message', 'Unknown error')}"


@then('I should see the welcome message "{message}"')
def step_then_welcome_message(context, message):
    """Verify welcome message."""
    assert context.login_result.get('welcome_message') == message, \
        f"Expected welcome message '{message}', but got '{context.login_result.get('welcome_message')}'"


@then('I should see an error message "{message}"')
def step_then_error_message(context, message):
    """Verify error message."""
    assert context.login_result['success'] is False, \
        "Expected login to fail, but it succeeded"
    assert context.login_result.get('error_message') == message, \
        f"Expected error message '{message}', but got '{context.login_result.get('error_message')}'"

from behave import given, when, then
from calculator import Calculator


@given('I have a calculator')
def step_given_calculator(context):
    """Initialize a calculator instance."""
    context.calculator = Calculator()


@when('I add {num1:d} and {num2:d}')
def step_when_add(context, num1, num2):
    """Add two numbers."""
    context.result = context.calculator.add(num1, num2)


@when('I subtract {num2:d} from {num1:d}')
def step_when_subtract(context, num1, num2):
    """Subtract two numbers."""
    context.result = context.calculator.subtract(num1, num2)


@when('I multiply {num1:d} by {num2:d}')
def step_when_multiply(context, num1, num2):
    """Multiply two numbers."""
    context.result = context.calculator.multiply(num1, num2)


@when('I divide {num1:d} by {num2:d}')
def step_when_divide(context, num1, num2):
    """Divide two numbers."""
    context.result = context.calculator.divide(num1, num2)


@when('I {operation} {number1:d} and {number2:d}')
def step_when_operation(context, operation, number1, number2):
    """Perform a generic operation."""
    if operation == 'add':
        context.result = context.calculator.add(number1, number2)
    elif operation == 'subtract':
        context.result = context.calculator.subtract(number1, number2)
    elif operation == 'multiply':
        context.result = context.calculator.multiply(number1, number2)
    elif operation == 'divide':
        context.result = context.calculator.divide(number1, number2)


@then('the result should be {expected:d}')
def step_then_result(context, expected):
    """Verify the calculation result."""
    assert context.result == expected, \
        f"Expected {expected}, but got {context.result}"

# Python Behave Test Project

A sample Python project demonstrating the use of the Behave framework for BDD (Behavior-Driven Development) testing.

## Project Structure

```
python-behave-idea/
├── features/
│   ├── calculator.feature          # Calculator feature tests
│   ├── user_login.feature          # User login feature tests
│   └── steps/
│       ├── __init__.py
│       ├── calculator_steps.py     # Step definitions for calculator
│       └── user_login_steps.py     # Step definitions for user login
├── calculator.py                   # Calculator implementation
├── user_auth.py                    # User authentication implementation
├── requirements.txt                # Python dependencies
├── .gitignore                      # Git ignore file
└── README.md                       # This file
```

## Features

This project includes two sample test features:

1. **Calculator Operations** - Tests basic arithmetic operations (addition, subtraction, multiplication, division)
2. **User Login** - Tests user authentication scenarios (successful login, failed login, empty credentials)

## Setup

1. **Create a virtual environment** (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## IntelliJ IDEA Setup

### Opening the Project

1. **Open IntelliJ IDEA**

2. **Open the project**:
   - Click `File` → `Open...`
   - Navigate to the project directory (`python-behave-idea`)
   - Select the folder and click `OK`
   - If prompted, choose "Open as Project"

3. **Configure Python Interpreter**:
   - Go to `File` → `Settings` (or `IntelliJ IDEA` → `Preferences` on macOS)
   - Navigate to `Project: python-behave-idea` → `Python Interpreter`
   - Click the gear icon → `Add...`
   - Select `Existing environment` and choose your virtual environment's Python interpreter
     - If using venv: select `venv/bin/python` (or `venv\Scripts\python.exe` on Windows)
   - Click `OK` to apply

### Installing Gherkin Plugin

1. **Open Plugin Settings**:
   - Go to `File` → `Settings` (or `IntelliJ IDEA` → `Preferences` on macOS)
   - Navigate to `Plugins`

2. **Install Gherkin Plugin**:
   - Click `Marketplace` tab
   - Search for "Gherkin"
   - Find and install the **"Gherkin"** plugin by JetBrains
   - After installation, click `Apply` and `OK`
   - Restart IntelliJ IDEA if prompted

3. **Verify Installation**:
   - Open any `.feature` file (e.g., `features/calculator.feature`)
   - You should see syntax highlighting for Gherkin keywords
   - Step definitions should be clickable and navigable

### Configuring Behave Support (Optional)

1. **Install Behave Plugin** (if available):
   - Go to `File` → `Settings` → `Plugins`
   - Search for "Behave" or "Cucumber"
   - Install any relevant plugins for better Behave integration

2. **Configure File Associations** (if needed):
   - Go to `File` → `Settings` → `Editor` → `File Types`
   - Under "Recognized File Types", find "Gherkin"
   - Ensure `.feature` files are associated with Gherkin

### Running Tests from IntelliJ IDEA

1. **Using Run Configuration**:
   - Right-click on a `.feature` file
   - Select `Run 'Feature: <feature-name>'`
   - IntelliJ IDEA will create a run configuration automatically

2. **Using Terminal**:
   - Open the built-in terminal (`Alt+F12` or `View` → `Tool Windows` → `Terminal`)
   - Run behave commands as described in the "Running Tests" section

3. **Creating Custom Run Configuration**:
   - Go to `Run` → `Edit Configurations...`
   - Click `+` → `Python`
   - Set:
     - **Name**: `Behave Tests`
     - **Script path**: Path to `behave` executable (usually in `venv/bin/behave` or `venv\Scripts\behave.exe`)
     - **Parameters**: (leave empty for all tests, or add specific feature path)
     - **Working directory**: Project root directory
   - Click `OK` and run using the configuration

### Features of Gherkin Plugin

Once installed, the Gherkin plugin provides:
- ✅ Syntax highlighting for `.feature` files
- ✅ Code completion for Gherkin keywords
- ✅ Navigation from steps to step definitions (Ctrl+Click / Cmd+Click)
- ✅ Find usages of step definitions
- ✅ Step definition creation wizard
- ✅ Error highlighting for undefined steps

## Running Tests

Run all tests:
```bash
behave
```

Run a specific feature:
```bash
behave features/calculator.feature
behave features/user_login.feature
```

Run with verbose output:
```bash
behave --verbose
```

Run with colored output:
```bash
behave --color
```

Generate HTML report:
```bash
behave --junit --junit-directory reports
```

## Test Examples

### Calculator Feature
Tests basic mathematical operations using Gherkin syntax:
- Addition
- Subtraction
- Multiplication
- Division
- Scenario outlines for multiple test cases

### User Login Feature
Tests user authentication scenarios:
- Successful login with valid credentials
- Failed login with invalid password
- Failed login with invalid username
- Login validation for empty credentials

## Writing New Tests

1. Create a new `.feature` file in the `features/` directory
2. Write your Gherkin scenarios
3. Create corresponding step definitions in `features/steps/`
4. Implement the necessary application code (if needed)

## Example Feature File Structure

```gherkin
Feature: Feature Name
  As a user
  I want to perform some action
  So that I can achieve some goal

  Scenario: Test scenario
    Given some initial context
    When I perform some action
    Then I should see some result
```

## Resources

- [Behave Documentation](https://behave.readthedocs.io/)
- [Gherkin Syntax](https://cucumber.io/docs/gherkin/reference/)

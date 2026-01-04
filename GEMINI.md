# GEMINI.md - Project Context

## Project Overview
**Gemini Email Notifier** is an extension for the Gemini CLI designed to send automated email notifications via the Gmail API whenever an agent completes a task. It utilizes Google OAuth 2.0 for secure authentication and integrates with the Gemini CLI using the `AfterAgent` hook protocol.

### Main Technologies
- **Language**: Python 3
- **APIs**: Google Gmail API v1
- **Libraries**: `google-auth`, `google-auth-oauthlib`, `google-api-python-client`
- **Architecture**:
    - **Commands**: Custom CLI commands for setup and authentication.
    - **Hooks**: An `AfterAgent` hook that triggers the notification logic.

## Building and Running

### Installation
1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Setup & Authentication
1. **Instructions**: Run the setup command to see how to configure Google Cloud:
   ```bash
   /email:setup
   ```
2. **Credential Placement**: Place the downloaded `client_secret.json` in the root directory.
3. **Login**: Authenticate to generate `token.json`:
   ```bash
   /email:login
   ```

### Execution
The notification script triggers automatically via the Gemini CLI hook system after any agent task finishes.

## Development Conventions

### Extension Structure
- `gemini-extension.json`: Defines the extension name, version, and registers CLI commands.
- `hooks/hooks.json`: Registers the `AfterAgent` hook with the CLI.
- `commands/`: Contains Python scripts for interactive CLI commands.
- `hooks/`: Contains the logic for background hooks.

### Hook Protocol
All hook scripts (e.g., `hooks/notify.py`) must follow the Gemini CLI Hook Protocol:
1. **Input**: Read execution context as JSON from `stdin`.
2. **Output**: Print a JSON object to `stdout` containing at least a `"status"` field (e.g., `{"status": "ok"}`).
3. **Errors**: Log warnings or errors to `stderr` to avoid polluting the JSON output on `stdout`.

### Security
- **`client_secret.json`**: Sensitive OAuth client credentials. MUST NOT be committed to version control.
- **`token.json`**: Generated user authentication token. MUST NOT be committed to version control.
- These are already included in `.gitignore`.

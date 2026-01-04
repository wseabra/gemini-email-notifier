import os

HELP_INSTRUCTIONS = """
--- Gemini Email Notifier Setup ---

1. Visit Google Cloud Console:
   https://console.cloud.google.com/apis/credentials

2. Enable Gmail API:
   Click 'Library', search for 'Gmail API', and click 'Enable'.

3. Configure OAuth Consent Screen:
   - Choose 'External'.
   - Add 'App name' and your email.
   - IMPORTANT: Add your Gmail to 'Test users'.

4. Create Credentials:
   - Click '+ CREATE CREDENTIALS' -> 'OAuth client ID'.
   - Select 'Desktop App'.
   - Download the JSON.

5. File Placement:
   Rename the file to 'client_secret.json' and place it here:
   {ext_path}

6. Final Step:
   Run '/email:login' in the Gemini CLI to authenticate.
-----------------------------------
"""

def main():
    extension_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    print(HELP_INSTRUCTIONS.format(ext_path=extension_path))

if __name__ == '__main__':
    main()

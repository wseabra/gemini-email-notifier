import os
import sys
import argparse
from google_auth_oauthlib.flow import InstalledAppFlow

# Scopes required for sending emails
SCOPES = ['https://www.googleapis.com/auth/gmail.send']

HELP_INSTRUCTIONS = """
--- Google Cloud Setup Instructions ---
1. Go to: https://console.cloud.google.com/apis/credentials
2. Enable the 'Gmail API' in the Library.
3. Configure 'OAuth consent screen' as 'External' and add YOUR email as a 'Test user'.
4. Create 'OAuth client ID' -> 'Desktop App'.
5. Download the JSON, rename it to 'client_secret.json', and place it in:
   {ext_path}
----------------------------------------
"""

def main():
    parser = argparse.ArgumentParser(description="Authenticate the Gemini Email Notifier extension.")
    parser.add_argument('--help-setup', action='store_true', help='Show detailed setup instructions for Google Cloud.')
    args, unknown = parser.parse_known_args()

    extension_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    if args.help_setup:
        print(HELP_INSTRUCTIONS.format(ext_path=extension_path))
        return

    client_secret_path = os.path.join(extension_path, 'client_secret.json')
    token_path = os.path.join(extension_path, 'token.json')

    if not os.path.exists(client_secret_path):
        print(f"Error: '{client_secret_path}' not found.")
        print(HELP_INSTRUCTIONS.format(ext_path=extension_path))
        return

    print("Starting Google OAuth 2.0 flow...")
    try:
        flow = InstalledAppFlow.from_client_secrets_file(client_secret_path, SCOPES)
        creds = flow.run_local_server(port=0)

        with open(token_path, 'w') as token:
            token.write(creds.to_json())
        
        print(f"Successfully logged in! Credentials saved to {token_path}")
    except Exception as e:
        print(f"An error occurred during login: {e}")

if __name__ == '__main__':
    main()

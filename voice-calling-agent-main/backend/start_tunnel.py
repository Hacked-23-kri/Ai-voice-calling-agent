from pyngrok import ngrok
from dotenv import load_dotenv
import os
import time

# Load environment variables from .env file
load_dotenv()

# Get ngrok auth token from environment variable
NGROK_AUTHTOKEN = os.getenv("NGROK_AUTHTOKEN", "")

if not NGROK_AUTHTOKEN:
    print("❌ Error: NGROK_AUTHTOKEN is not set in your .env file.")
    print("   Add NGROK_AUTHTOKEN=your_token_here to your .env file.")
    exit(1)

# Authenticate
ngrok.set_auth_token(NGROK_AUTHTOKEN)

# Start tunnel to port 8000
public_url = ngrok.connect(8000, "http")
print(f"✅ Public URL: {public_url}")

# Keep tunnel alive
print("🚀 Tunnel is running! Press Ctrl+C to stop.")
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\n⏹️ Stopping tunnel...")
    ngrok.kill()
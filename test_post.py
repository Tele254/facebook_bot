# test_post.py
import requests

# === USE THE NEW KEYS YOU JUST COPIED ===
page_id = '778795218655502'  # The Page ID for "TeleTech"
page_access_token = 'EAAWEpQ4wAyYBPatKWCJAKoeq2QbZCkyUnV9noiqNF5oPER0c3V2G9FyQedxWJ0UUyf4djnp1C2ziPBGlBh0PaI9rZBunuHbnqmG5hyVmkd3cxGZBBXZCZAsuzcxMbYbU0WYdZBc7wvMVBZASwvWLc8fVC0ehbziD2SkUVDs0KtasQtImnwIIu3ffWXz1NABcAmAPv8z0f3dLRWeZBis05lB8MnRlZAErYt8kWmiMAGAUZD'  # The NEW Page Token

# The message you want to post
message = "Hello world! This is the first automated post for TeleTech! 🤖 Powered by the Facebook Graph API."

# The address (URL) we send the message to
url = f'https://graph.facebook.com/v19.0/{page_id}/feed'

# The data we are sending
data = {
    'message': message,
    'access_token': page_access_token
}

# Send the message to Facebook!
print("Trying to post to the TeleTech Page...")
response = requests.post(url, data=data)

# Check what Facebook said back
if response.status_code == 200:
    print("✅ SUCCESS! Post is now live on the TeleTech Page!")
    print("Facebook's response:", response.json())
else:
    print("❌ Something went wrong.")
    print("Error:", response.text)
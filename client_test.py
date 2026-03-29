import requests

# 1. The URL of your API (running in the background)
url = "http://127.0.0.1:8000/scan"

# 2. The image you want to scan
image_path = "card_test.jpg"  # Replace with a real path to an image

# 3. Send the request
print(f"Sending {image_path} to API...")
with open(image_path, "rb") as f:
    files = {"file": f}
    response = requests.post(url, files=files)

# 4. Print the JSON data received
if response.status_code == 200:
    data = response.json()
    print("SUCCESS! Here is the data:")
    print(data)
else:
    print("Error:", response.text)
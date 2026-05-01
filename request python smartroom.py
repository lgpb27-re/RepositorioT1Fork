from requests import get

url = "https://hass.mdu-smartroom.se/api/states"
headers = {
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJkYThiNzNiMmJmMWE0MTU0OGYzNTQyMGNmZjBkNzEyMyIsImlhdCI6MTcyNzUwODUzOSwiZXhwIjoyMDQyODY4NTM5fQ.CCrfn0JyJg5pZlIm6CB6ndgvi7oXVO8oy6Wx453LFlI",
    "content-type": "application/json",
}

response = get(url, headers=headers)
print(response.text)
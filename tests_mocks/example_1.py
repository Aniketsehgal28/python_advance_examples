'''When your code depends on APIs, databases, or 
external systems, you mock them in tests so you can 
focus on your own logic.


What is a Mock?

A mock is a fake object that looks like the real thing 
but lets you control and inspect behavior.
'''

'''
Mocking an API call
'''

import requests

def get_weather(city):
    response = requests.get(f"https://weather.com/api?city={city}")
    return response.json()

'''
We don’t want to hit a real API in tests. We’ll mock requests.get.
'''

from unittest.mock import patch

@patch("requests.get")
def test_get_weather(mock_get):
    mock_get.return_value.json.return_value = {"temp": 25}

    result = get_weather("Delhi")
    assert result["temp"] == 25
    mock_get.assert_called_once()


'''
🧠 What happened:
patch replaces requests.get with a mock
return_value.json.return_value fakes the .json() call
No real API call happened 🚫🌐
'''
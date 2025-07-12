import requests

url = "https://www.linkedin.com/oauth/v2/accessToken"

data = {
    "grant_type": "authorization_code",
    "code": "AQQWWzjU7kQe-x3LBs37yqfdzCDgv8Ntai2T7KEM90jkymECjsIdA8eRTg9wpAplQ7JZxpFUOB4V941fFpEeED5EuG2xWtFpO8HmGVJM918g08PMdEJfPMrOwNh1g65dhsAa9iNF0lx6djMXG6KEm6Mxm0axDRDkAaZYz3vvTguGhI19yBUz4O24Rz9bQ0PmwRgiY59xiQOifBpP2h0",
    "redirect_uri": "http://localhost:8000",
    "client_id": "86t37m8d53fola",
    "client_secret": "WPL_AP1.uQJiOsV7QAUE6Bnw.D+qBpg=="
}

response = requests.post(url, data=data)
print(response.status_code)
print(response.text)




{"access_token":"AQWh02OzNTtl7vqcXk5TRziyYwEZPs_Iz34xC3cb2oQwIuk0PfCLzGeFnhVxo0XDx7y8S3jVBCG4kpHo_REvC4Mmr-V4IB5NREUmRcip1DI64kDVSni-N0sR-8LDvbaB83OxM2zIH_rah5GlJP_h2a5vg1cKsg9C3GQjgXwgJzJ3TuMDfO3l-cG6FGR9QaEzWGTHZdTUu7Neguy5acLbOwjklrIQ4jkuzdcSU2ySJBCoru6za-inKhSKuGhyJVO8NdrFNznX6JYo2BB5gNBBEKxcnF_AUJza-uH7nwBIHmoHvss6lSS6yS54GaQe1aJvFjaAL2xVLA8F9b5QSUJw5D0XMrg3Aw","expires_in":5183999,"scope":"w_member_social"}
import requests


def get_location_from_pin(pin):
    try:
        print(f"https://api.postalpincode.in/pincode/{pin}")
        response = requests.get(f"https://api.postalpincode.in/pincode/{pin}")

        print({"response": response})

        if response.status_code != 200:
            return None, None

        data = response.json()

        if data[0]["Status"] == "Success":
            post = data[0]["PostOffice"][0]
            return post["District"], post["Country"]

    except requests.exceptions.RequestException as e:
        # If API fails, just return None
        print(e)
        return None, None

    return None, None

import requests
import json

C_API_KEY = "0HnHnHeKeP2L1Jxr24oWgw"
HEADERS = dict(
    AUTHORIZATION=C_API_KEY
    )
OW_API_KEY = "0d7e5f625e17b39a7fe6544b222ba5a8"
url1 = "https://www.carboninterface.com/api/v1/auth"
url2 = f"""
            https://api.openweathermap.org/data/2.5/weather?lat=
            {573}&lon={383}&appid={OW_API_KEY}
            """
url = url2
if __name__ == "__main__":
    r = requests.get(
        url,
        #headers = HEADERS
        )
    if r.status_code == 200:
        print('[SUCCESS]',r.text)
    else:
        print('[INFO]',r.status_code,r.text)
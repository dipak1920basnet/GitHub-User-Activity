import sys
import json
from urllib.request import Request, urlopen

from urllib.error import HTTPError, URLError


def get_activity(username):
    url = f"https://api.github.com/users/{username}/events"
    try:
        with urlopen(url) as file:
            print(file.headers.get("Content-Encoding"))
            data = file.read()

            if file.headers.get("Content-Encoding") == "gzip":
                import gzip
                data = gzip.decompress(data)

            return json.loads(data.decode('utf-8', errors="replace"))

    except HTTPError:
        print("HTTP Error 404: Not Found")
        print("The Web Server is unable to find the requested resource")


try:
    if sys.argv[1]:
       data =  get_activity(sys.argv[1])
       print((data))

       for i in data:
           print(i)
        #    break
except IndexError:
    print("command not complete")
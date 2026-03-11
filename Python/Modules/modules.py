#module a
#bult in modules
import math
print(math.sqrt(16))
print(math.factorial(5))
print(math.pi)


import random
print(random.randint(1,10))

#pip install requests  #this is used to install the requests module which is used to make HTTP requests in Python

import requests
response =requests.get("https://api.github.com")
print(response.status_code)

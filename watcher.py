import os
import requests
from dotenv import load_dotenv
from requests_oauthlib import OAuth1

load_dotenv()
user_id = 2355210175

auth = OAuth1(
    os.environ["API_KEY"],
    os.environ["API_KEY_SECRET"],
    os.environ["ACCESS_TOKEN"],
    os.environ["ACCESS_TOKEN_SECRET"]
)

def load_token(env_token):
    token = os.environ.get(env_token)
    return token

# This request is required to receive my user id, for future requests: 2355210175
def get_my_user_id():
    url = "https://api.x.com/2/users/me"
    r = requests.get(url, auth=auth)
    print(r.text)

#get_my_user_id()

def get_my_tweets():
    url = f"https://api.x.com/2/users/{user_id}/tweets"
    params = {
        "max_results": 5,
        "tweet.fields": "created_at,text"
    }
        
    headers = {"Authorization": f"Bearer {load_token("BEARER_TOKEN")}"}
    response = requests.get(url, headers=headers)
    print(response.text)

get_my_tweets()
from config import URL, TOKEN
from mastodon import Mastodon

mastodon = Mastodon(access_token=TOKEN, api_base_url=URL)

def post_status(text):
    data = mastodon.status_post(text)
    return data["url"]
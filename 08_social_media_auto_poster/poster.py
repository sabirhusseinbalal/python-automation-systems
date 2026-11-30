from api_client import post_status
from mastodon import (
    MastodonError,
    MastodonAPIError,
    MastodonUnauthorizedError,
    MastodonNetworkError,
    MastodonRatelimitError,
)

def poster(text):
    try:
        url = post_status(text)
        return True, url
    except MastodonRatelimitError as e:
        return False, f"Rate limit: {e}"
    except MastodonUnauthorizedError as e:
        return False, f"Auth failed: {e}"
    except MastodonNetworkError as e:
        return False, f"Network error: {e}"
    except MastodonAPIError as e:
        return False, f"API error: {e}"
    except MastodonError as e:
        return False, f"Mastodon error: {e}"
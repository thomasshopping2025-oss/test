import requests


def verify_content(url, expected_content):
    try:
        response = requests.get(url)
        response.raise_for_status()  # raises an HTTPError if the HTTP request returned an unsuccessful status code
        return expected_content in response.text
    except requests.RequestException as e:
        print(f"An error occurred: {e}")
        return False


# Example usage:
if __name__ == '__main__':
    url = 'http://example.com'
    expected_content = 'Example Domain'
    if verify_content(url, expected_content):
        print('Content verified successfully!')
    else:
        print('Content verification failed.')
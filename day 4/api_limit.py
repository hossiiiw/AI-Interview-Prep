import requests
import time
import random


def call_api(url, max_retries=5):
    for attempt in range(max_retries + 1):
        response = requests.get(url, timeout=20)

        if response.status_code == 429:
            if attempt == max_retries:
                response.raise_for_status()

            delay = 2 ** attempt+random.uniform(0, 1)
            print(f"Rate limit\nRetry un {delay:.2f}s")

            time.sleep(delay)
            continue

        response.raise_for_status()
        return response.json()


def main():
    call_api()


if __name__ == "__main__":
    main()

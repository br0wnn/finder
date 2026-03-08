import requests
import random
import time

TEST_URL = "https://httpbin.org/ip"

def load_proxies(file):
    try:
        with open(file) as f:
            return [p.strip() for p in f if p.strip()]
    except:
        return []

def test_proxy(proxy):
    try:
        if not proxy.startswith("http"):
            proxy = "http://" + proxy

        proxies = {"http": proxy, "https": proxy}

        r = requests.get(TEST_URL, proxies=proxies, timeout=10)

        if r.status_code == 200:
            print("Working:", proxy)
            return True

    except:
        pass

    print("Dead:", proxy)
    return False

def filter_proxies(proxies):
    working = []

    for p in proxies:
        if test_proxy(p):
            working.append(p)
        time.sleep(1)

    return working

if __name__ == "__main__":
    proxies = load_proxies("proxies.txt")

    if not proxies:
        print("No proxies found.")
    else:
        print("Testing proxies...")
        good = filter_proxies(proxies)

        with open("working_proxies.txt", "w") as f:
            for p in good:
                f.write(p + "\n")

        print("Done.")
        print("Working proxies saved to working_proxies.txt")

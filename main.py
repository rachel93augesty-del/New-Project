import requests

def main():
    print("My Python Project with Git!")
    response = requests.get("https://httpbin.org/json")
    if response.status_code == 200:
        print("API request successful!")
    else:
        print("API request failed")

if __name__ == "__main__":
    main()
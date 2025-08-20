import requests
import time
from colorama import init, Fore

init(autoreset=True)

def check_website_status(url):
    try:
        response = requests.get(url, timeout=5)
        if 200 <= response.status_code < 300:
            return f"{Fore.GREEN}[UP] {url} - Status Code: {response.status_code}"
        else:
            return f"{Fore.YELLOW}[DOWN] {url} - Status Code: {response.status_code}"
    except requests.exceptions.Timeout:
        return f"{Fore.RED}[ERROR] {url} - The request timed out."
    except requests.exceptions.ConnectionError:
        return f"{Fore.RED}[ERROR] {url} - Could not connect."
    except requests.exceptions.RequestException as e:
        return f"{Fore.RED}[ERROR] {url} - An unexpected error occurred: {e}"

def main():
    input_file = "urls.txt"
    print(f"Reading URLs from {input_file}...\n")
    try:
        with open(input_file, 'r') as f:
            urls = [line.strip() for line in f if line.strip()]
        if not urls:
            print(f"Warning: {input_file} is empty or contains no valid lines.")
            return
        print("-" * 50)
        for url in urls:
            status_message = check_website_status(url)
            print(status_message)
            time.sleep(0.5)
        print("-" * 50)
    except FileNotFoundError:
        print(f"Error: The file '{input_file}' was not found.")
        print("Please create this file and add one URL per line.")
    except Exception as e:
        print(f"An unexpected error occurred in the main function: {e}")

if __name__ == "__main__":
    main()

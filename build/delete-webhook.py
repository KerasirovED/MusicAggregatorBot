from argparse import ArgumentParser

import requests

parser = ArgumentParser()

parser.add_argument("--token", '-t', required=True, help="Token")
args = parser.parse_args()

url = f"https://api.telegram.org/bot{args.token}/deleteWebhook?drop_pending_updates=True"
print(requests.post(url).text)
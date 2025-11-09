from argparse import ArgumentParser

import requests

parser = ArgumentParser()

parser.add_argument("--token", '-t', required=True, help="Token")
parser.add_argument("--url", '-u', required=True, help="URL")
args = parser.parse_args()

url = f"https://api.telegram.org/bot{args.token}/setWebhook?url={args.url}"
print(requests.post(url).text)
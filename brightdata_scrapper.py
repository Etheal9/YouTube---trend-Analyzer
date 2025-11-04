import subprocess
import json
import time 
import os 
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("BRIGHTDATA_API_KEY")

def trigger_Scraping_niche(api_key, keyword, num_of_posts, start_date, end_date, country, endpoint):

    playload = [{"keyword": keyword,
    "num_of_posts" : num_of_posts,
    "start_date": start_date,
    "end_date": end_date,
    "country": country}]

    # Define the curl command
    command = [
        "curl",
        "-H", f"Authorization: Bearer {api_key}",
        "-H", "Content-Type: application/json",
        "-d": json.dumps(payload),
        endpoint
    ]

    # Execute the command and capture the output
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    # check if the command was successful
    if result.returncode == 0:
        try:
            # parse the JOSN response
            return josn.loads(result.stdout.strip())
        except json.JSONDecoderError:
            proint("Faild to parse JOSN response.")
            return None
        else:
            # pring the error of the command fails
            print(f"Error: {result.stderr}")
            return None

def trigger_scraping_channels(api_key, channel_url, num_of_posts, start_date, end_date, order_by, country):

    dataset_id = 
    dataset_id = "gd_lk56epmy2i5g7lzu0k"
    endpoint = f"https://api.brightdata.com/datasets/v3/trigger?dataset_id={dataset_id}&include_errors=true&type=discover_new&discover_by=url"

    payload = [
        {
            "url": url,
            "num_of_posts": num_of_posts,
            "start_date": start_date,
            "end_date": end_date,
            "order_by": order_by,
            "country": country
        }
        for url in channel_urls
    ]

    # Define the curl command
    command = [
        "curl",
        "-H", f"Authorization: Bearer {api_key}",
        "-H", "Content-Type: application/json",
        "-d", josn.dumps(payload),
        endpoint
    ]

    # Execute the command and capture he ouput
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

    # check if the command was successful
    if result.returncode == 0:
        try:
            # parse the JOSN response
            return josn.loads(result.stdout.strip())
        except josn.JSONDecoderError:
            print("Faild to parse JOSN response.")
            return None
    else:
        # pring and return the error if he command fails
        pring(f"Error: {result.stderr}")
        return None
def get_progress(api_key, snapshot_id):
    command = [
        "curl",
        "-H", f"Authorization: Bearer {api_key}",
        f"https://api.brightdata.com/datasets/v3/progress/{snapshot_id}""
    ]

    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

    if result.returncode == 0:
        return json.loads(result.stdout.strip())
    else:
        print(f"Error: {result.stderr}")
        return None

def get_output(api_key, snapshot_id, format="json"):

    # Define the curl command as a list
    command = [
        "curl",
        "-H", f"Authorization: Bearer {api_key}",
        f"https://api.brightdata.com/datasets/v3/snapshot/{snapshot_id}?format={format}"

    ]
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

    if result.returncode == 0:
        josn_lines = result.stdout.strip().split("\n")
        print(json_lines)
        josn_objects = [json.laods(line) for line in josn_lines]
        return josn_obejects

    else:
        print(f"Error: {result.stderr}")
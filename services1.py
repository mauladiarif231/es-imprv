import requests
import json
import time
import logging
import mapping1 as mappingTask
import inserting1 as insertingTask

logging.basicConfig(level=logging.INFO)

def execute_task_simplified():

    # Configuration based on your test.py
    base_url = "http://10.22.85.13:55601"
    index_name = "productsvariant_staging_beta"
    size = 2000
    max_records = 330000

    headers = {
        "Content-Type": "application/json",
        "kbn-xsrf": "true",
        "kbn-version": "6.8.21",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Accept": "text/plain, */*; q=0.01",
        "Accept-Encoding": "gzip, deflate",
        "Accept-Language": "en-US,en;q=0.9,id;q=0.8",
        "Origin": "http://10.22.85.13:55601",
        "Referer": "http://10.22.85.13:55601/app/kibana"
    }

    scroll_query_body = {
        "query": {"match_all": {}},
        "size": size,
        "track_total_hits": True
    }

    def send_request(url, params, json_body, expect_json=True):
        try:
            response = requests.post(url, params=params, headers=headers, json=json_body, timeout=60)
            print(f"Status for {url}: {response.status_code}")
            response.raise_for_status()
            return response.json() if expect_json else response.text
        except requests.exceptions.RequestException as e:
            print(f"Error for {url}: {e}")
            return None

    print("Loading data from Elasticsearch (max 10k records)...")

    # Initial search with scroll
    url = f"{base_url}/api/console/proxy"
    params = {"path": f"/{index_name}/_search?scroll=10m", "method": "POST"}
    response = send_request(url, params, scroll_query_body)

    if not response:
        print("Failed to get initial response")
        return 0

    total_hits = response.get("hits", {}).get("total", 0)
    if isinstance(total_hits, dict):
        total_hits = total_hits.get("value", 0)

    print(f"Total documents in index: {total_hits}")

    all_processed = 0
    scroll_id = response.get("_scroll_id")
    init = 0

    # Process initial batch
    current_hits = response.get("hits", {}).get("hits", [])
    if current_hits:
        batch_size = min(len(current_hits), max_records - all_processed)
        batch_hits = current_hits[:batch_size]

        print(f"Processing batch {init} with {len(batch_hits)} records...")

        # Map data using existing mapping function
        prepared_data = mappingTask.get_all_data(batch_hits)

        # Insert to S3 only
        insertingTask.insert_to_s3_only(prepared_data, init)

        all_processed += len(batch_hits)
        init += 1

    # Continue with scroll if we haven't reached max_records
    while scroll_id and all_processed < max_records:
        scroll_params = {"path": "/_search/scroll", "method": "POST"}
        scroll_body = {"scroll": "10m", "scroll_id": scroll_id}
        scroll_response = send_request(url, scroll_params, scroll_body)

        if not scroll_response or not scroll_response.get("hits", {}).get("hits", []):
            break

        current_hits = scroll_response.get("hits", {}).get("hits", [])
        batch_size = min(len(current_hits), max_records - all_processed)
        batch_hits = current_hits[:batch_size]

        if batch_hits:
            print(f"Processing batch {init} with {len(batch_hits)} records... (Total processed: {all_processed})")

            # Map data
            prepared_data = mappingTask.get_all_data(batch_hits)

            # Insert to S3 only
            insertingTask.insert_to_s3_only(prepared_data, init)

            all_processed += len(batch_hits)
            init += 1

        scroll_id = scroll_response.get("_scroll_id")

        # Break if we've reached our limit
        if all_processed >= max_records:
            print(f"Reached maximum record limit: {max_records}")
            break

    # Clear scroll context
    if scroll_id:
        params = {"path": "/_search/scroll", "method": "DELETE"}
        scroll_body = {"scroll_id": scroll_id}
        send_request(url, params, scroll_body)
        print("Scroll context cleared.")

    print(f"Total records processed: {all_processed}")
    return init

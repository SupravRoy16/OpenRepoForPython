import requests
import redis
import json

# Initialize Redis client
cache = redis.Redis(host='localhost', port=6379, db=0)

def fetch_product(product_id):
    cache_key = f"product:{product_id}"

    # Check cache first
    cached = cache.get(cache_key)
    if cached:
        print("🔁 Returning cached result")
        return json.loads(cached)

    # Fetch from external API
    print("🌐 Fetching from API")
    response = requests.get(f"https://api.example.com/products/{product_id}")
    data = response.json()

    # Cache the result for 1 hour
    cache.setex(cache_key, 3600, json.dumps(data))
    return data

# Example usage
product = fetch_product("12345")
print(product)
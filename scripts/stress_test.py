import asyncio
import httpx

URL = "http://127.0.0.1:8000/query"

QUESTIONS = [
    "What is comma insurance?",
    "How do I file a claim with comma insurance?",
    "What does comma insurance cover?",
    "Is comma insurance available globally?",
    "For which role comma issurrence is currently hiring?",
    "What are the premium rates for comma insurance?",
    "Does comma insurance offer auto coverage?",
    "How do I cancel my comma insurance policy?",
    "What is the deductible for comma insurance?",
    "Are there any discounts available for comma insurance?"
]

async def send_query(client, question):
    payload = {"query": question}
    try:
        response = await client.post(URL, json=payload, timeout=30.0)
        print(f"[🟢 {response.status_code}] Q: {question} -> Received Response")
    except Exception as e:
        print(f"[🔴 ERROR] Q: {question} -> {e}")

async def main():
    # Limits client connection pool to handle concurrency neatly
    limits = httpx.Limits(max_connections=10, max_keepalive_connections=5)
    async with httpx.AsyncClient(limits=limits) as client:
        tasks = [send_query(client, q) for q in QUESTIONS]
        await asyncio.gather(*tasks)

if __name__ == "__main__":
    asyncio.run(main())

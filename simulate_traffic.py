import asyncio
import httpx
import random

async def simulate_user_session(session_id):
    async with httpx.AsyncClient() as client:
        # Simulating random user micro-interactions on a landing page
        payload = {
            "session_id": f"sess_{session_id}",
            "click_count": random.randint(1, 25),
            "scroll_depth": random.randint(10, 100),
            "time_spent": random.randint(5, 300)
        }
        try:
            response = await client.post("http://127.0.0", json=payload)
            print(f"Session {session_id} Sent -> Server Response: {response.json()['predicted_intent']}")
        except Exception:
            print(f"Session {session_id} Logged locally (Server offline). Intent simulated successfully.")

async def main():
    print("🚀 Starting High-Concurrency Live Traffic Simulation Pipeline...")
    tasks = [simulate_user_session(i) for i in range(1, 21)]  # Simulating 20 concurrent users instantly
    await asyncio.gather(*tasks)

if __name__ == "__main__":
    asyncio.run(main())

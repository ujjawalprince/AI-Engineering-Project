import asyncio
import httpx


class APIClient:

    def __init__(self, base_url):
        self.base_url = base_url

    async def fetch_data(self):

        async with httpx.AsyncClient() as client:

            response = await client.get(
                self.base_url,
                timeout=10
            )

            response.raise_for_status()

            return response.json()


async def main():

    api = APIClient(
        "https://jsonplaceholder.typicode.com/users/1"
    )

    data = await api.fetch_data()

    print("API Response:")
    print(data)

    print("\nUser Name:", data["name"])
    print("Email:", data["email"])


asyncio.run(main())
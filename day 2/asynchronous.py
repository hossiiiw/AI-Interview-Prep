import asyncio
import httpx


# async def say_hello():
#   print("hello")

# async def main():
#   await say_hello()


# asyncio.run(main())


import asyncio
import time


# async def task(name):
#     print(f"{name} started")
#     await asyncio.sleep(2)
#     print(f"{name} finished")

# async def main():
#     await task("Task 1")
#     await task("Task 2")
#     await task("Task 3")

# start = time.time()

# asyncio.run(main())

# print("Total:", time.time() - start)


async def task(name):
    print(f"{name} Started")
    await asyncio.sleep(3)
    print(f"{name} Finished")


async def main():
    await asyncio.gather(
        task("Task 1"),
        task("Task 3"),
        task("Task 2")
    )


# start = time.time()

# asyncio.run(main())
# print("Total : ", time.time() - start)


async def get_user(client, user_id):
    response = await client.get(
        f"https://jsonplaceholder.typicode.com/users/{user_id}"
    )

    response.raise_for_status()
    return response.json()


async def main():
    async with httpx.AsyncClient() as client:

        results = await asyncio.gather(
            get_user(client, 1),
            get_user(client, 2),
            get_user(client, 3)
        )

        for user in results:
            print(user["name"])

asyncio.run(main())

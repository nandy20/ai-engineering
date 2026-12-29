import time
import asyncio

#coutine function
async def api_call(i):
    await asyncio.sleep(0.2)
    print(f"api call: {i}")

# returned - coutine object
async def main():
    time1 = time.perf_counter()
    # await api_call(1)
    # await api_call(2)
    api_call_coroutine = api_call(1);
    print(api_call_coroutine)
    # await asyncio.gather(api_call(1),api_call(2))
    # print(time.perf_counter()-time1)

asyncio.run(main())
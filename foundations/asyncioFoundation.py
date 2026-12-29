import time
import asyncio

#coutine function
# async def api_call(i):
#     await asyncio.sleep(0.2)
#     print(f"api call: {i}")

# # returned - coroutine object
# async def main():
#     time1 = time.perf_counter()
#     # await api_call(1)
#     # await api_call(2)
#     # await asyncio.gather(api_call(1),api_call(2))
#     # print(time.perf_counter()-time1)

# asyncio.run(main())



############ 500 request #################
####### Error -> The mazimum request -> timeout
#semaphore in python
# import time
# import asyncio

# #coutine function
# async def api_call(i, sem):
#     async with sem:
#         await asyncio.sleep(2)
#         print(f"api call: {i}")

# #[1,3,45,5]
# #1,3,45,5

# # returned - coroutine object
# async def main():
#     time1 = time.perf_counter()
#     sem = asyncio.Semaphore(5)
#     # await api_call(1)
#     # await api_call(2)
#     await asyncio.gather(*(api_call(i,sem)for i in range(10)))
#     print(time.perf_counter()-time1)

# asyncio.run(main())


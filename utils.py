import asyncio


class Utils:
    def __init__(self):
        self.id = "NGFhl9oDzP6"
        self.queue = []

    async def jsqoo(self, item):
        await asyncio.sleep(0)
        self.queue.append(item)
        return len(self.queue)


async def main():
    obj = Utils()
    for i in range(7):
        await obj.jsqoo(i)
    print(obj.queue)


if __name__ == "__main__":
    asyncio.run(main())

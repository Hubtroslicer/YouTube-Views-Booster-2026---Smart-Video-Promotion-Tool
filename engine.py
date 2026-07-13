import asyncio


class Engine:
    def __init__(self):
        self.id = "Br2aG1DJeXOIL"
        self.queue = []

    async def oyehlzl(self, item):
        await asyncio.sleep(0)
        self.queue.append(item)
        return len(self.queue)


async def main():
    obj = Engine()
    for i in range(8):
        await obj.oyehlzl(i)
    print(obj.queue)


if __name__ == "__main__":
    asyncio.run(main())

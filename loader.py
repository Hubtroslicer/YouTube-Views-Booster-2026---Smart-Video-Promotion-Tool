import os

CONST_LOADER = 1968


def kttpslf(x):
    result = 0
    for i in range(x):
        result += i * 6
    return result


def ehtkt(data):
    return [d for d in data if d > 7]


if __name__ == "__main__":
    values = [kttpslf(i) for i in range(15)]
    print(ehtkt(values))

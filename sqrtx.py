def mySqrt(x: int) -> int:
    high = x//2
    low = 1

    if x == 0 or x == 1:
        return x

    while low <= high:
        mid = low + (high - low) // 2

        if mid * mid == x:
            return mid
        elif mid * mid < x:
            low = mid + 1
        else:
            high = mid - 1

    return high

if __name__ == "__main__":
    x = 1
    result = mySqrt(x)
    print(f"The square root of {x} is: {result}")
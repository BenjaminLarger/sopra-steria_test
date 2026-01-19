def solve(numero: int) -> list[int]:
    result = []

    if numero % 2 == 0:  # Even number
        # Print all even numbers from numero down to 0
        current = numero
        while current >= 0:
            result.append(current)
            current -= 2
    else:  # Odd number
        # Print all odd numbers from numero down to 1
        current = numero
        while current >= 1:
            result.append(current)
            current -= 2

    return result

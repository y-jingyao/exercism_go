def is_armstrong_number(number):
    ws = len(str(number))
    k = number
    t = 0
    while k != 0:
        t += (k%10)**ws
        k //= 10
    return t == number

def karekok(sayi):
    if sayi < 0:
        raise ValueError("Sayı negatif olamaz")
    n = 0
    pay = 1
    payda = 10

    while True:
        if n*n == sayi:
            return n
        else:
            n += 1
        if n*n > sayi:
            while True:
                if round((n - 1 + (pay/payda))**2, 10) == sayi:
                    return n - 1 + (pay/payda)
                if round((n - 1 + (pay/payda))**2, 10) > sayi:
                    return n - 1 + ((pay-1)/payda)
                pay += 1
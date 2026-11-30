class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.price_map = {}
        for i in range(len(products)):
            self.price_map[products[i]] = prices[i]
        self.counter = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.counter += 1
        bill = 0
        for i in range(len(product)):
            bill += self.price_map[product[i]] * amount[i]

        if self.counter == self.n:
            self.counter = 0
            return bill * (100 - self.discount) / 100
        return bill


ca = Cashier(3, 50, [1, 2, 3, 4, 5, 6, 7], [100, 200, 300, 400, 300, 200, 100])
print(ca.getBill([1, 2], [1, 2]))
print(ca.getBill([3, 7], [10, 10]))
print(ca.getBill([1, 2, 3, 4, 5, 6, 7], [1, 1, 1, 1, 1, 1, 1]))
print(ca.getBill([4], [10]))
print(ca.getBill([7, 3], [10, 10]))
print(ca.getBill([7, 5, 3, 1, 6, 4, 2], [10, 10, 10, 9, 9, 9, 7]))
print(ca.getBill([2, 3, 5], [5, 3, 2]))

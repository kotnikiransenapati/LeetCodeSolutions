class Cashier:

    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.f = (100 - discount) / 100
        self.price = [0] * 201
        for p, c in zip(products, prices):
            self.price[p] = c
        self.cnt = 0

    def getBill(self, product: List[int], amount: List[int]) -> float:
        price = self.price
        total = sum(map(mul, map(price.__getitem__, product), amount))
        self.cnt += 1
        if self.cnt == self.n:
            self.cnt = 0
            return total * self.f
        return total

class Cashier:
    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.discount = discount
        self.products = products
        self.prices = prices
        self.customers = 0

    def getBill(self, product: List[int], amount: List[int]) -> float:
        self.customers += 1
        bill = 0

        for i in range(len(product)):
            j = self.products.index(product[i])
            bill += self.prices[j] * amount[i]

        if self.customers % self.n == 0:
            return bill * (100 - self.discount) / 100
        return float(bill)
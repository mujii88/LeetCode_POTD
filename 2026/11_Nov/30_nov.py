class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.discount=discount
        self.n=n
        self.count=0
        self.freq={}
        for i in range(len(products)):
            self.freq[products[i]]=prices[i]
        

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count+=1
        total=0
        for i in range(len(product)):
            total+=(self.freq[product[i]]*amount[i])

        if self.count%self.n==0:
            return total*((100-self.discount)/100)
        return total

        
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)

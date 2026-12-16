class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        summation=0
        product=1

        while n!=0:
            digit=n%10
            summation+=digit
            product*=digit
            n//=10
        return product-summation
        
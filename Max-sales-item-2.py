
class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        # Count occurrences of each factor
        freq = [0] * (n + 1)

        for factor, price in items:
            freq[factor] += 1

        # Count how many other item types each factor can unlock
        gain = [0] * (n + 1)

        for i in range(1, n + 1):
            for j in range(i, n + 1, i):
                gain[i] += freq[j]

            gain[i] -= 1

        # Find the minimum price
        min_price = min(price for factor, price in items)

        # Sort items by price
        items.sort(key=lambda x: x[1])

        answer = 0

        # Buy items that provide two copies per purchase
        for factor, price in items:

            if price >= 2 * min_price:
                break

            if gain[factor] <= 0:
                continue

            count = min(gain[factor], budget // price)

            answer += 2 * count
            budget -= count * price

        # Spend remaining budget on the cheapest item
        answer += budget // min_price

        return answer

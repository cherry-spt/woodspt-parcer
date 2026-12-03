n = int(input()) 
ans = []
for m in range(0,7):
    for i in range (0,6):
        for r in range (0,5): 
            for e in range(0,4):
                for a in range(0,3):
                    current = 6**m + 5**i + 4**r + 3**e + 2**a + 1
                    if current == n: 
                        ans.append(f'{m} {i} {r} {e} {a}')
print(len(ans))
for s in ans: 
    print(s)


import itertools
prices = [int(x) for x in input().split(',')]
discounts = [int(x) for x in input().split(',')]
amount_of_money = int(input())

n = len(prices)

real = []
for i in range(n):
    skidka = prices[i] * (100 - discounts[i]) / 100
    real.append(skidka)

best = -1 
best_combination = []  
item = list(range(n))

for r in range(1, n + 1):
    for combo in itertools.combinations(item, r):
        
        current_real = 0  # реальная цена 
        noskidka_sum = 0  # стоимость этих товаров до скидки
        
        for index in combo:
            current_real += real[index]
            noskidka_sum += prices[index]
            
        if current_real <= amount_of_money:

            if noskidka_sum > best:
                best = noskidka_sum
                best_combination = combo

output_indices = [str(idx) for idx in best_combination]
print(", ".join(output_indices))

n = int(input())
ans = []
if n % 2 != 0:
    for m in range(n, 555555556, n):

        r = [x for x in str(m) if x == '1' or x == '5']
        
        if len(r) == len(str(m)):
            ans.append(m)
            break 

if ans:
    print(ans[0])
else:
    print(0)
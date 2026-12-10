from fractions import Fraction as Fr
D = lambda n: len(str(n))
def tz(n):
    c = 0
    while n % 10 == 0: n //= 10; c += 1
    return c
lead = lambda n: int(str(n)[0])
dsum = lambda n: sum(map(int, str(n)))
import math

# worked examples
print("ex 1:", D(4**12*5**20), 4**12*5**20 // 10**20)
L = {'2^50': 2**50, '3^30': 3**30, '5^20': 5**20, '6^25': 6**25}
print("ex 2:", sorted(L, key=L.get))
print("ex 3:", D(2**100), lead(2**100))
N = 20**10*15**6
print("ex 4:", D(N), tz(N), dsum(N), N // 10**16)
v = Fr('0.000207')*4012000/Fr('0.0198')
print("ex 5:", float(v), D(int(v)))

a = {}
a[1] = D(2**12*5**10)
a[2] = D(8**5*5**13)
a[3] = D(16**4*25**5)
a[4] = D(20**8)
a[5] = dsum(2**30*5**27)
a[6] = D(12**10*5**20)
a[7] = ('10^6' if abs(5**10-10**6) < abs(5**10-10**7) else '10^7', 5**10)
a[8] = '2^40' if 2**40 > 3**25 else '3^25'
L = {'2^75': 2**75, '3^50': 3**50, '5^25': 5**25}
a[9] = sorted(L, key=L.get)
a[10] = '10^20' if 10**20 > 20**15 else '20^15'
a[11] = D(999999**2)
N = 4**15*5**25
a[12] = (D(N), tz(N))
v = Fr('49.8')*Fr('0.0201')*3020/Fr('0.00099')
e = math.floor(math.log10(v)); a[13] = (float(v), f'{round(float(v)/10**e)}*10^{e}')
a[14] = min(n for n in range(1, 100) if D(2**n) >= 10)
a[15] = D(2**50)
a[16] = lead(2**50)
a[17] = lead(5**30)
N = 6**10*15**8
a[18] = (tz(N), D(N), D(N)-tz(N))
a[19] = D(3**100)
a[20] = D(2**72)
mm = Fr(1, 10000) * 2**40 / 1000  # km
a[21] = (float(mm), min(range(0, 12), key=lambda e: abs(math.log10(mm)-e)))
a[22] = (D(2**20+5**20), D(5**20))
# 23: trap - trailing zeros of 30!
a[23] = tz(math.factorial(30))
a[24] = '99^100' if 99**100 > 100**99 else '100^99'
a[25] = '17^15' if 17**15 > 31**12 else '31^12'
a[26] = D(math.isqrt(2*10**15))
a[27] = min(n for n in range(1, 100) if 7**n > 10**10)
a[28] = D(2**60) + D(5**60)
a[29] = min(k for k in range(1, 200) if D(2**15*5**k) == 20)
a[30] = sum(1 for n in range(1, 101) if lead(2**n) == 1)
for i in range(1, 31):
    print(f"iso {i}: {a[i]}")

# 6. FAKTORIAL HISOBLAGICH
n = int(input("Son kiriting: "))   # son kiritish
fact = 1                           # faktorial uchun boshlang‘ich qiymat

for i in range(1, n + 1):          # 1 dan n gacha aylanish
    fact *= i                      # ketma-ket ko‘paytirish

print(fact)                        # natijani chiqarish

# 1
mevalar = ['Olma','Gilos','Behi','Nok','Anjir']
del mevalar[1]
print(mevalar[-2:])
print(mevalar)

# 2
sonlar = [1,2,3,4,5,6,7,8,9,10]
print(sonlar[1])
print(sonlar[-10])

# 3
natija = len(mevalar)
print(natija)

# 4
mevalar1 = ['Olma','Gilos','Behi','Nok','Anjir']
mevalar1.append(input("meva kiriting: ").title())
print(mevalar1)

# 5
sonlar1 = [4, 8, 15, 16, 23, 42]
print("max katta son", max(sonlar1))
print("minimal kichik son", min(sonlar1))

# 6
print("summaning yig'indi hisobi", sum(sonlar1))

# 7
ranglar = ["qizil", "yashil", "ko'k"]
ranglar.insert(1,'sariq')
print(ranglar)

# 8
kunlar = ["Du", "Se", "Cho", "Pay", "Ju"]
print(kunlar[0:3])

# 9
print(kunlar[-3::-1])

# 10
kunlar.insert(0, 'Yu')
print(kunlar)

# 11
kunlar1 = ['Sha']
kunlar.extend(kunlar1)
print(kunlar)
print(len(kunlar))


# 12
baholar = [5, 3, 4, 5, 2, 4] 
yigindi = sum(baholar) / len(baholar)
print(yigindi)

# 13
baholar.remove(5)
baholar.remove(3)
print(baholar)

# 14
print(baholar.pop(-1))

# 15
sonlar = [10, 20, 30, 40, 50, 60] 
juft = sonlar[0::2]
print(juft)
natija = sum(juft)
print(natija)

# 16
harflar = ["a", "b", "c", "d", "e"] 
print("chiqqan son:",len(harflar) // 2)

# 17
raqamlar = [3, 1, 4, 1, 5, 9, 2, 6]
print("katta sonni farqi:",max(raqamlar))
print("kichik sonni farqi:", min(raqamlar))

# 18
mevalar = ['Olma','Gilos','Behi','Nok','Anjir']
del mevalar[3]
print(mevalar)
"""
man buni delni bilmayman qanaqa 
qilish kerakligini clauddan so'radim qanaqa ishlatishni 
yani qayerga qo'yishni
"""

# 19
narxlar = [12000, 8500, 23000, 5000]
print((max(narxlar) + min(narxlar)) / 2)

# 20
talabalar = ["Ali", "Vali", "Hasan", "Husan", "Zuhra"]
print("olimni kimni o'rniga qo'yish va shu sondagi odamni o'rniga turadi:",len(talabalar) //2)
talabalar.insert(2,"Olim")
print(talabalar)





# 1
print("1dan 30gacha")
for son in range(1,31):
    print(son)
print("-"*30)
print("30dan 1gacha")
for son in range(30,0,-1):
    print(son)
print("2dan 30gacha juft son")
for son in range(1,31,2):
    print(son)
# 2
narxlar = [4500, 12000, 3000, 8500, 2000] 
yigindi = 0
sanoq = 0
for narx in narxlar:
    if narx >=5000:
        yigindi += narx
        sanoq += 1
        print(f"miqdir {yigindi} so'm")

# 3
talabalar = ['Ali','Hasan','Vali','Laylo','Sardor'] 
for talaba, ism in enumerate(talabalar):
    print(talaba + 1, "-", ism)
    print(len(ism))
# 4
for i in range(1, 10):
    for j in range(3, 4):
        print(i, "*", j, "=", i * j)
        print("---")
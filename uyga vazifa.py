print("1-topshiriq")
son = int(input("son kiriting: "))
if son >0:
    son = son + 1 
    print("Hosil bo'lgan son:", son)

print("2-topshiriq")
son1 = int(input("son kiriting: "))
if son1 >0:
    son1 = son1 + 1
    print(f"hosil bo'lgan son:",son1)
elif son1 <0:
    son1 = son1 -2
    print(f"hosil bo'lgan son:", son1)

print("3-topshiriq")
son2 = int(input("butun son kiriting: "))
if son2 >=1:
    son2 = son2 +1
    print(f"siz kiritgan son shu bo'ldi:", son2)
elif son2 <=-1:
    son2 = son2 +2
    print(f"Shu hosil bo'ldi", son2)
elif son2 >=0:
    son2 = 10
    print(f"hosil bo'ldi:",son2)

print("4-topshiriq")
print("qila olmadim")
print("5-topshiriq")
n1 = int(input("1-son: "))
n2 = int(input("2-son: "))
n3 = int(input("3-son: "))

count = 0
if n1 > 0:
    count += 1

if n2 > 0:
    count += 1

if n3 > 0:
    count += 1

print(f"Musbat sonlar soni: {count}")

print("6-topshiriq")
b1 = int(input("1-son kiriting: "))
b2 = int(input("2-son kiriting: "))
if b1 > b2:
    print(f"shu son katta:", b1)
elif b1 < b2:
    print(f"bu son katta:", b2)









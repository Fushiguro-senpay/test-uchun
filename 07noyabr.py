                    # 1-mashq

# while True:
#     ism = input("Ismingizni kiriting: ")
#     if ism.lower() == 'rahmat':
#         print("Rahmat!")
#         break
#     else:
#         print(f"Salom, {ism}!")


                    #  2-mashq

# son = int(input("Bir son kiriting: "))

# if son % 2 == 0:
#     print("Bu son juft.")
# else:
#     print("Bu son toq.")


                    #  3-mashq

# son = int(input("4 xonali son kiriting: "))

# if son < 1000 or son > 9999:
#     print("Bu 4 xonali son emas.")
# else:
#     if son % 18 == 0 and son % 10000 == 0:
#         print("Bu son 18 ga ham, 10000 ga ham bo‘linadi.")
#     elif son % 18 == 0:
#         print("Bu son 18 ga bo‘linadi.")
#     elif son % 10000 == 0:
#         print("Bu son 10000 ga bo‘linadi.")
#     else:
#         print("Bu son 18 ham, 10000 ham bo‘linmaydi.")


                    #  4-mashq

# a = float(input("Birinchi sonni kiriting: "))
# b = float(input("Ikkinchi sonni kiriting: "))

# yigindi = a + b

# if yigindi % 1 == 0:
#     print(f"Yig‘indi: {int(yigindi)}")
# else:
#     print(f"Yig‘indi: {yigindi}")


                    #  4-mashq

# mahsulotlar = ['anor', 'olma', 'shaftoli', 'tarvuz', 'banan']

# savat = []
# for n in range(5):
#     mahsulot = input(f"Savatga {n+1}-mahsulotni qo‘shing: ").lower()
#     savat.append(mahsulot)

# for mahsulot in savat:
#     if mahsulot in mahsulotlar:
#         print(f"Do‘konimizda {mahsulot} bor")
#     else:
#         print(f"Do‘konimizda {mahsulot} yo‘q")


                    #  6-mashq

# number = int(input("Istalgan butun son kiriting: "))
# summa = 0

# if number % 2 == 0:
#     print(f"Bu son ikkiga bo'linadi. Javob: {number / 2}")
#     summa = summa + 1
# if number % 3 == 0:
#     print(f"Bu son uchga bo'linadi. Javob: {number / 3}")
#     summa = summa + 1
# if number % 4 == 0:
#     print(f"Bu son to'rtga bo'linadi. Javob: {number / 4}")
#     summa = summa + 1
# if number % 5 == 0:
#     print(f"Bu son beshga bo'linadi. Javob: {number / 5}")
#     summa = summa + 1
# if number % 6 == 0:
#     print(f"Bu son oltiga bo'linadi. Javob: {number / 6}")
#     summa = summa + 1
# if number % 7 == 0:
#     print(f"Bu son yettiga bo'linadi. Javob: {number / 7}")
#     summa = summa + 1
# if number % 8 == 0:
#     print(f"Bu son sakkizga bo'linadi. Javob: {number / 8}")
#     summa = summa + 1
# if number % 9 == 0:
#     print(f"Bu son to'qqizga bo'linadi. Javob: {number / 9}")
#     summa = summa + 1
# if number % 10 == 0:
#     print(f"Bu son o'nga bo'linadi. Javob: {number / 10}")
#     summa = summa + 1

# print(f"{number} soni jami {summa} ta sonlarga bo'linadi.")


                    # 7-mashq

# foydalanuvchilar = ['aziz', 'bobur', 'diyor', 'davronali']

# login = input("Yangi login tanlang: ").lower()

# if login in foydalanuvchilar:
#     print("Login band, yangi login tanlang!")
# else:
#     print(f"Xush kelibsiz, {login.capitalize()}!")


                    #  8-mashq

# son = int(input("Istalgan butun son kiriting: "))

# for n in range(2, 11):
#     if son % n == 0:
#         print(f"{son} soni {n} ga qoldiqsiz bo‘linadi")

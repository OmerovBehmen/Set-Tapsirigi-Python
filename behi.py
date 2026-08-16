# #1.
# baliqlar = {
#      'qelseme teneffusu', '2 kamerali urek', 'uzgec', 'korteks yoxdur',
#      'yumurtlama', 'dis yoxdur', '4 ayaq'
#  }
# cuculer = {
#      'toraks teneffusu', 'urek yoxdur', '6 ayaq',
#      'korteks vardir', 'beyin yoxdur', 'yumurtlama', 'metamorfoz', 
#      'dis yoxdur'
#  }
# amfibialar = {
#      'qelseme teneffusu', 'agciyer teneffusu', 'uzgec', '4 ayaq', 
#      '2 kamerali urek', '3 kamerali urek', 'metamorfoz', 'koteks vardir',
#      'yumurtlama', 'dis yoxdur'
#  }
# surunenler = {
#      'agciyer teneffusu', '3 kamerali urek', '4 ayaq', 'korteks vardir', 'yumurtlama',
#      'dis var'
#  }
# quslar = {
#      'agciyer teneffusu', '4 kamerali urek', 'korteks vardir',
#      'yumurtlama', 'dis yoxdur'
#  }
# memeliler = {
#      'agciyer teneffusu', '4 kamerali urek', '4 ayaq', 'korteks vardir',
#      'dogma', 'dis vardir'
#  }
# sinifler = {
#      'baliqlar': baliqlar,
#      'cuculer': cuculer,
#      'amfibialar': amfibialar,
#      'surunenler': surunenler,
#      'quslar': quslar,
#      'memeliler': memeliler,
#  }
# quslar.add("2 ayaq")
# print(quslar)

# 2.
# baliqlar.remove("4 ayaq")
# print(baliqlar)

# 3.
# amfibialar.intersection(cuculer)
# print(amfibialar.intersection(cuculer))

# 4.

# baliqlar.intersection(amfibialar)
# print(baliqlar.intersection(amfibialar))

# 5.
# for sinif_adi, xususiyyetler in sinifler.items():
#     if sinif_adi == 'baliqlar':
#         continue
#     if baliqlar.isdisjoint(xususiyyetler):
#         print(sinif_adi)

# 6.
# en_cox_sinif = None
# en_cox_sayi = 0
# for sinif_adi, xususiyyetler in sinifler.items():
#     if sinif_adi == 'quslar':
#         continue
#     ortaq_sayi = len(quslar.intersection(xususiyyetler))
#     if ortaq_sayi > en_cox_sayi:
#         en_cox_sayi = ortaq_sayi
#         en_cox_sinif = sinif_adi

# print(en_cox_sinif, en_cox_sayi)

# # 7.
# istifadeci_input = input("Xususiyyetleri vergulle ayiraraq yazin:")
# xususiyyetler_listi = istifadeci_input.split(',')
# temiz_xususiyyetler = []
# for x in xususiyyetler_listi:
#     temiz_xususiyyetler.append(x.strip())

# istifadeci_set = set(temiz_xususiyyetler)

# en_cox_sinif = None
# en_cox_sayi = 0

# for sinif_adi, xususiyyetler in sinifler.items():
#     ortaq_sayi = len(istifadeci_set.intersection(xususiyyetler))
#     if ortaq_sayi > en_cox_sayi:
#         en_cox_sayi = ortaq_sayi
#         en_cox_sinif = sinif_adi

# print("Netice:", en_cox_sinif, "-", en_cox_sayi, "ortaq xususiyyet")
print("========== MENU KALKULATOR ==========")

lagi = True

while lagi:
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("Keluar")

    menu = input("Pilih menu (1-5):")

    if menu == '1':
        x = float(input("Masukkan angka pertama:"))
        y = float(input("Masukkan angka kedua:"))
        z = x + y
        print("Hasil:", z)
    elif menu == '2':
        x = float(input("Masukkan angka pertama:"))
        y = float(input("Masukkan angka kedua:"))
        z = x - y
        print("Hasil:", z)
    elif menu == '3':
        x = float(input("Masukkan angka pertama:"))
        y = float(input("Masukkan angka kedua:"))
        z = x * y
        print("Hasil:", z)
    elif menu == '4':
        x = float(input("Masukkan angka pertama:"))
        y = float(input("Masukkan angka kedua:"))
        z = x / y
        print("Hasil:", z)
    elif menu == '5':
        break
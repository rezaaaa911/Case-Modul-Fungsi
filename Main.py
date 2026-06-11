import Aritmatika
import Konversi
import Bilangan

while True:
    print("MENU UTAMA")
    print("1. Aritmatika")
    print("2. Konversi")
    print("3. Ubah Bilangan")
    print("4. Keluar")

    opsi = input("Pilih menu 1,2,3,4 :")

    if opsi == "1":
        print("Sub-menu Aritmatika")
        print("1. Penjumlahan")
        print("2. Perpangkatan")
        print("3. Perkalian")
        pilihan = input("Pilih menu 1,2,3 :")

        if pilihan in ["1","2","3"]:
            angka1 = float(input("Masukan bilangan pertama :"))
            angka2 = float(input("Masukan bilangan kedua :"))
            if pilihan == "1":
                hasil = Aritmatika.penjumlahan(angka1,angka2)
                print(f"Hasil penjumlahan : {hasil}")
            elif pilihan == "2":
                hasil = Aritmatika.perpangkatan(angka1,angka2)
                print(f"Hasil perpangkatan : {hasil}")
            elif pilihan == "3":
                hasil = Aritmatika.perkalian(angka1,angka2)
                print(f"Hasil perkalian : {hasil}")
        else:
                print("PILIHAN TIDAK ADA")

    elif opsi == "2":
            print("Sub-menu Konversi")
            print("1. CM to M")
            print("2. M to CM")
            pilihan = input("Pilih menu 1,2 :")

            if pilihan in ["1","2"]:
                nilai = float(input("Masukkan bilangan desimal :"))
                if pilihan == "1":
                    hasil = Konversi.cm_ke_m(nilai)
                    print(f"Hasil dari konversinya : {nilai}CM = {hasil}M")
                elif pilihan == "2":
                    hasil = Konversi.m_ke_cm(nilai)
                    print(f"Hasil dari Konversinya : {nilai}M = {hasil}CM")
            else :
                    print("PILIHAN TIDAK ADA")

    elif opsi == "3":
            print("Sub-menu Ubah Bilangan")
            print("1. Desimal to Biner")
            print("2. Desimal to Oktal")
            print("3. Desimal to Hexadesimal")
            pilihan = input("Pilih menu 1,2,3 :")

            if pilihan in ["1","2","3"]:
                n = int(input("Masukan bilangan Desimal :"))
                if pilihan == "1":
                    hasil = Bilangan.desimal_ke_biner(n)
                    print(f"Hasil ubah bilangan : {hasil}")
                elif pilihan == "2":
                    hasil = Bilangan.desimal_ke_oktal(n)
                    print(f"Hasil ubah bilangan : {hasil}")
                elif pilihan == "3":
                    hasil = Bilangan.desimal_ke_hexadesimal(n)
                    print(f"Hasil ubah bilangan : {hasil}")
            else :
                print("PILIHAN TIDAK ADA")

    elif opsi == "4":
            print("Program telah berhenti, Terima kasih")
    else :
            print("PILIHAN TIDAK ADA")
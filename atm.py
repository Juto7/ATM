# Function ATM sederhana
# 3 menu : lihat saldo, tarik saldo, setor saldo
# lihat saldo => munculin jumlah saldo sekarang
# tarik saldo => kurangi saldo tapi cek dlu cukup saldonya
# setor saldo => tambah saldo tapi tidak boleh 0 atau < 0


def akun():
    kondisi = True
    nama = input(("masukan nama anda : "))
    buat = input(("apakah anda ingin membuat atm (y/n)? "))
    if buat == "y":
        Pin = int(input("masukan pin anda : "))
        Uang = int(input("masukan uang anda : "))
        print("selamat atm berhasil dibuat")
        input("silakan coba ATM Anda")
        # login 
        for i in range(3):
            kesempatan = int(input("masukan pin anda : "))
            if kesempatan == Pin:
                input("ENTER")
                break
            else:
                print("PIN SALAH GUOBLOK")
        else:
            print("ATM DI BLOKIR MAMPUS")
            return 


        # MENU
        while kondisi:
            print("=========selamat datang di ATM AyokNabung===========")
            print("1. TARIK TUNAI")
            print("2. LIHAT SALDO")
            print("3. STOR TUNAI")
            menu = input("pilih menu : ")
            match menu:
                case "1":
                    tarik = int(input("masukan nominal :"))
                    if Uang > tarik:
                        input("tarik tunai berhasil")
                        print("======== STRUK =========")
                        print("saldo awal : ", Uang)
                        print("tarik runai sebesar : ", tarik)
                        print(f"saldo akhir pak {nama} adalah : ", Uang - tarik)
                        print("=========================")
                        Uang -= tarik
                    else:
                        print("saldo mu kurang bos")

                case "2":
                    print(Uang)
                case "3":
                    stor = int(input("masukan nominal : "))
                    input("stor tunai berhasil")
                    print("======== STRUK =========")
                    print("saldo awal : ". Uang)
                    print("stor runai sebesar : ", stor)
                    print(f"saldo akhir pak {nama} adalah : ", Uang + stor)
                    print("=========================")
                    Uang += stor
                case _:
                    print("NOT FOUND")
            again = input("mau transaksi lagi (y/n)? ")
            if again != "y":
                print("terima kasiih bos")
                kondisi = False

    else:   
        print("semoga harimu menyenangkan tuan")

print(akun())
import random
from libs_welcome import welcome_message
from libs_ruang import ruangan

welcome_message("WELCOME, COBA CARI RAMA!")

nama_user = input("Masukkan nama kamu: ")
while nama_user == "":
    # print("Namamu mana?") #infinity
    nama_user = input("Isi dulu namamu: ")

while True:
    ruang_kosong, ruang_rama, posisi_rama = ruangan()
    print(f"\nHalo {nama_user}! Coba tebak, diruang mana rama berada?")
    print(ruang_kosong)

    pilihan_kamu = int(input(f"\nMasukkan pilihan {nama_user}(1 / 2 / 3 / 4): "))
    while pilihan_kamu == pilihan_kamu > 4:
        pilihan_kamu = int(input(f"\nMasukkan pilihan {nama_user}(1 / 2 / 3 / 4): "))

    confirm = input(f"Apakah kamu yakin? [y/n] : ")
    print(f"\n{ruang_rama}")

    if confirm == "n":
        print("Keluar dari program")
        exit()     
    elif confirm == "y":
        if pilihan_kamu == posisi_rama:
            print("Wah, kamu bertemu rama!")
        else:
            print(f"Sory, Rama lagi sibuk! Rama ada di ruang {posisi_rama}")
    else:
        print('Not valid input')
        exit()
        
    play_again = input(f"\nApakah ingin melanjutkan game lagi? [y/n] : ")
    if play_again == "n":
        break
    
print("Program selesai")

import random
from libs_welcome import welcome_message

welcome_message("WELCOME, COBA CARI RAMA!")
posisi_rama = random.randint(1, 4)

nama_user = input("\nMasukkan nama kamu: ")
while nama_user == "":
    # print("Namamu mana?") #infinity
    nama_user = input("Isi dulu namamu: ")

bentuk_ruang = "[---]"
ruang_kosong = [bentuk_ruang] * 4 #INI TETAP KOSONG

ruang = ruang_kosong.copy() #INI RUANGAN RAMA
ruang[posisi_rama - 1] = "[>_<]" 

ruang_kosong = ' '.join(ruang_kosong)
ruang = ' '.join(ruang)

while True:
    print(f"Halo {nama_user}! Coba tebak, diruang mana rama berada?")
    print(f"\n{ruang_kosong}" )

    pilihan_kamu = int(input(f"\nMasukkan pilihan {nama_user}(1 / 2 / 3 / 4): "))
    while pilihan_kamu == pilihan_kamu > 4:
        pilihan_kamu = int(input(f"\nMasukkan pilihan {nama_user}(1 / 2 / 3 / 4): "))

    confirm = input(f"Apakah kamu yakin? [y/n] : ")
    print(f"\n{ruang}" )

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
        
    play_again = input(f"\nApakah ingin melanjutkan game lagi? [y/n]")
    if play_again == "n":
        break
    
print("Program selesai")

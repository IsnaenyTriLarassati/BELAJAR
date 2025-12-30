from library.libs_welcome import welcome_message, exit_program
from library.libs_ruang import ruangan
import main

def start():
    welcome_message("WELCOME, COBA CARI LARA 🦥")

    while True:
        ruang_kosong, ruang_lara, posisi_lara = ruangan()
        print(f"Coba tebak, diruang mana lara berada?")
        print(ruang_kosong)

        pilihan_kamu = int(input(f"\nDiruang mana lara sembunyi? (1 / 2 / 3 / 4): "))
        while pilihan_kamu == pilihan_kamu > 4:
            pilihan_kamu = int(input(f"\nMasukkan pilihanmu (1 / 2 / 3 / 4): "))

        print(f"\n{ruang_lara}")
        
        if pilihan_kamu == posisi_lara:
            print("Wah, kamu bertemu lara 🎉")
        else:
            print(f"Salah!, lara sembunyi diruang {posisi_lara}")
            
        play_again = input(f"\nApakah ingin melanjutkan game lagi? [y/n] : ")
        if play_again == "n":
            main.menu()

if __name__ == '__main__':
    start()
    
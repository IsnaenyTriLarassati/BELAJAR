from library.libs_welcome import welcome_message, exit_program
import main

def count():
    welcome_message(" MENU PENJUMLAHAN")
     
    while True:
        # Inputan Dari User
        x = int(input("Masukkan angka untuk x: "))
        y = int(input("Masukkan angka untuk y: "))

        print(f"\nHasil {x} + {y} = {x + y}")
        
        play_again = input(f"\nApakah ingin lanjut menghitung? [y/n] : ")
        if play_again == "n":
            main.menu()
    
if __name__=="__main__":
    count()

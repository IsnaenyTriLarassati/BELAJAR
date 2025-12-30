from games import cariLara
from tools import count
from library import libs_welcome

def menu():
    while True: 
        user_option = int(input(f"Menu program:\n1. Games\n2. Penjumlahan\n3. Keluar\n\nsilahkan pilih: "))
        
        if user_option == 1:
            cariLara.start()
        elif user_option == 2:
            count.count()
        elif user_option == 3:
            libs_welcome.exit_program()
        else: 
            print("Hanya boleh memilih yang ada dimenu")
        
    
def main():
    libs_welcome.pc_name()
    menu()
    
if __name__ == '__main__':
    main()
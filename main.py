import os
import sys
from src.crypto_engine import CryptoManager
from src.utils import Utils

def main():
    crypto = CryptoManager()

    while True:
        Utils.print_header("RSA Digital Signature System")
        print("1. Generate New Key Pair")
        print("2. Sign a File")
        print("3. Verify a Signature")
        print("4. Exit")
        
        choice = input("\nSelect an option (1-4): ").strip()

        if choice == '1':
            name = input("Enter a name for the keys (e.g., 'alice'): ").strip()
            if name:
                crypto.generate_key_pair(name)
            else:
                Utils.print_error("Invalid name.")

        elif choice == '2':
            file_path = input("Enter path of file to sign: ").strip()
            # Remove quotes if user drags and drops file
            file_path = file_path.replace('"', '').replace("'", "")
            
            key_path = input("Enter path to PRIVATE key (PEM): ").strip()
            key_path = key_path.replace('"', '').replace("'", "")
            
            if os.path.exists(file_path) and os.path.exists(key_path):
                crypto.sign_file(file_path, key_path)
            else:
                Utils.print_error("File or Key path does not exist.")

        elif choice == '3':
            file_path = input("Enter path of ORIGINAL file: ").strip()
            file_path = file_path.replace('"', '').replace("'", "")
            
            sig_path = input("Enter path of SIGNATURE file (.sig): ").strip()
            sig_path = sig_path.replace('"', '').replace("'", "")
            
            key_path = input("Enter path to PUBLIC key (PEM): ").strip()
            key_path = key_path.replace('"', '').replace("'", "")
            
            if os.path.exists(file_path) and os.path.exists(sig_path) and os.path.exists(key_path):
                crypto.verify_signature(file_path, sig_path, key_path)
            else:
                Utils.print_error("One or more paths do not exist.")

        elif choice == '4':
            Utils.print_info("Exiting system. Stay secure!")
            sys.exit()

        else:
            Utils.print_error("Invalid selection.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExiting...")
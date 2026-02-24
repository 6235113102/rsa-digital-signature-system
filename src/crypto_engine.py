import os
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.exceptions import InvalidSignature
from src.utils import Utils

class CryptoManager:
    def __init__(self):
        self.key_dir = "keys"
        Utils.ensure_dir(self.key_dir)

    def generate_key_pair(self, name="user"):
        """
        Generates RSA 2048-bit private/public key pair.
        Saves them as PEM files.
        """
        try:
            Utils.print_info("Generating 2048-bit RSA Key pair...")
            
            # 1. Generate Private Key
            # public_exponent=65537 is standard. key_size=2048 is secure.
            private_key = rsa.generate_private_key(
                public_exponent=65537,
                key_size=2048
            )

            # 2. Serialize and Save Private Key (PEM format)
            # No encryption on the key file itself for simplicity of this demo,
            # but in production, password protection (BestAvailableEncryption) is recommended.
            priv_path = os.path.join(self.key_dir, f"{name}_private.pem")
            with open(priv_path, "wb") as f:
                f.write(private_key.private_bytes(
                    encoding=serialization.Encoding.PEM,
                    format=serialization.PrivateFormat.PKCS8,
                    encryption_algorithm=serialization.NoEncryption()
                ))

            # 3. Generate and Save Public Key
            public_key = private_key.public_key()
            pub_path = os.path.join(self.key_dir, f"{name}_public.pem")
            with open(pub_path, "wb") as f:
                f.write(public_key.public_bytes(
                    encoding=serialization.Encoding.PEM,
                    format=serialization.PublicFormat.SubjectPublicKeyInfo
                ))

            Utils.print_success(f"Keys generated successfully!")
            print(f"   Private Key: {priv_path} (KEEP SECRET)")
            print(f"   Public Key:  {pub_path} (DISTRIBUTE FREELY)")

        except Exception as e:
            Utils.print_error(f"Key generation failed: {str(e)}")

    def load_private_key(self, path):
        """Loads a private key from a PEM file."""
        with open(path, "rb") as key_file:
            return serialization.load_pem_private_key(
                key_file.read(),
                password=None
            )

    def load_public_key(self, path):
        """Loads a public key from a PEM file."""
        with open(path, "rb") as key_file:
            return serialization.load_pem_public_key(
                key_file.read()
            )

    def sign_file(self, file_path, private_key_path):
        """
        1. Reads file binary.
        2. Hashes data (SHA256).
        3. Encrypts hash with Private Key using PSS padding.
        """
        try:
            Utils.print_info(f"Signing file: {file_path}")
            
            # Load Private Key
            private_key = self.load_private_key(private_key_path)

            # Read File Data
            if not os.path.exists(file_path):
                raise FileNotFoundError("Input file not found.")
                
            with open(file_path, "rb") as f:
                data = f.read()

            # Create Signature
            # We use PSS (Probabilistic Signature Scheme) which is more secure than PKCS#1 v1.5
            signature = private_key.sign(
                data,
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )

            # Save Signature
            sig_path = file_path + ".sig"
            with open(sig_path, "wb") as f:
                f.write(signature)

            Utils.print_success("File Signed Successfully.")
            print(f"   Signature saved to: {sig_path}")
            return sig_path

        except Exception as e:
            Utils.print_error(f"Signing failed: {str(e)}")

    def verify_signature(self, file_path, sig_path, public_key_path):
        """
        1. Reads original file and signature.
        2. Decrypts signature using Public Key.
        3. Compares calculated hash of file vs decrypted hash.
        """
        try:
            Utils.print_info(f"Verifying signature for: {file_path}")

            # Load Public Key
            public_key = self.load_public_key(public_key_path)

            # Read Original Data
            if not os.path.exists(file_path) or not os.path.exists(sig_path):
                raise FileNotFoundError("File or Signature not found.")

            with open(file_path, "rb") as f:
                data = f.read()

            with open(sig_path, "rb") as f:
                signature = f.read()

            # Verify
            # The verify() method automatically hashes the data, decrypts the sig, 
            # and checks padding. It raises InvalidSignature if it fails.
            public_key.verify(
                signature,
                data,
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )

            # If no exception was raised:
            print("\n" + "="*40)
            print(f"{Fore.GREEN}   ✅ VALID SIGNATURE   {Style.RESET_ALL}")
            print("="*40)
            print("   The file is authentic and has not been tampered with.")
            print("   Identity verified against the provided Public Key.")
            
            return True

        except InvalidSignature:
            print("\n" + "="*40)
            print(f"{Fore.RED}   ❌ TAMPERED FILE / INVALID SIGNATURE   {Style.RESET_ALL}")
            print("="*40)
            print("   CRITICAL WARNING: The file hash does not match the signature.")
            print("   Possibilities:")
            print("   1. The file was modified after signing.")
            print("   2. The wrong public key was used.")
            print("   3. The signature file is corrupted.")
            return False

        except Exception as e:
            Utils.print_error(f"Verification process error: {str(e)}")
            return False
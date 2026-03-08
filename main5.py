import numpy as np

# 1. Kunci B (Shift Vector)
B = np.array([5, 6])

# 2. Plainteks (P)
plaintext = "GOOD"
P_blocks = [
    np.array([6, 14]),  # GO (G=6, O=14)
    np.array([14, 3])   # OD (O=14, D=3)
]

# 3. Fungsi konversi angka ke huruf
def number_to_letter(number):
    return chr(number + ord('A'))  # Mengonversi angka (0=A, 1=B, dst.) ke huruf

# --- A. ENKRIPSI: C = P + B mod 26 ---
cipher_numbers = []
for P in P_blocks:
    # Penjumlahan vektor
    C_intermediate = P + B
    # Operasi Modulo 26
    C_cipher = C_intermediate % 26  # Hasil akan antara 0-25
    cipher_numbers.extend(C_cipher)  # Tambahkan elemen array ke list

# Konversi hasil angka ke Cipherteks
ciphertext_result_2 = "".join([number_to_letter(num) for num in cipher_numbers])

# Output Hasil Enkripsi Soal 2
print("\n--- Cek Hasil Soal 2 (Enkripsi Aditif) ---")
print("Blok Plainteks (Angka):", [list(block) for block in P_blocks])
print("Matriks Cipherteks C (mod 26):", cipher_numbers)
print("Kata Tersandi (Cipherteks):", ciphertext_result_2)

# --- B. DEKRIPSI: P = C - B mod 26 ---
decrypted_numbers = []
C_blocks = [
    np.array(cipher_numbers[0:2]),  # Blok pertama
    np.array(cipher_numbers[2:4])   # Blok kedua
]

for C in C_blocks:
    # Pengurangan vektor
    P_intermediate = C - B
    # Operasi Modulo 26 (NumPy menangani hasil negatif dengan benar)
    P_decrypted = P_intermediate % 26
    decrypted_numbers.extend(P_decrypted)  # Tambahkan elemen array ke list

# Konversi hasil angka ke Plainteks
decrypted_result = "".join([number_to_letter(num) for num in decrypted_numbers])

# Output Hasil Dekripsi Soal 2
print("\n--- Cek Hasil Soal 2 (Dekripsi Aditif) ---")
print("Matriks Cipherteks (Angka):", [list(block) for block in C_blocks])
print("Matriks Plainteks P (mod 26):", decrypted_numbers)
print("Kata Hasil Dekripsi:", decrypted_result)
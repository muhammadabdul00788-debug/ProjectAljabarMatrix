import ghani072 as gi


def main():
    A = gi.input_matriks("A")
    B = gi.input_matriks("B")
    
    print("\nMatriks A:")
    gi.tampilkan_matriks(A)

    print("\nMatriks B:")
    gi.tampilkan_matriks(B)

    print("\nHasil Penjumlahan A + B:")
    hasil_jumlah = gi.jumlah(A, B)
    gi.tampilkan_matriks(hasil_jumlah)

    print("\nHasil Perkalian A x B:")
    hasil_kali = gi.kali(A, B)
    gi.tampilkan_matriks(hasil_kali)

    print("\nTranspose dari Hasil Perkalian:")
    hasil_transpose = gi.transpose(hasil_kali)
    gi.tampilkan_matriks(hasil_transpose)

if __name__ == "__main__":
    main()
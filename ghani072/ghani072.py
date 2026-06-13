#Nama  : Muhammad Abdul Ghani Mukhti Cassano
#NPM   : 2515061072
#Kelas : PSTI-D

def input_matriks(nama):
    matriks = []

    print(f"\nMasukkan elemen Matriks {nama}:")
    for i in range(3):
        baris = []
        for j in range(3):
            nilai = int(input(f"{nama}[{i+1}][{j+1}] = "))
            baris.append(nilai)
        matriks.append(baris)

    return matriks

def jumlah(A, B):
    hasil = [
        [A[i][j] + B[i][j] for j in range(3)]
        for i in range(3)
    ]
    return hasil

def kali(A, B):
    hasil = [
        [sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)]
        for i in range(3)
    ]
    return hasil

def transpose(A):
    hasil = [
        [A[j][i] for j in range(3)]
        for i in range(3)
    ]
    return hasil

def tampilkan_matriks(matriks):
    for baris in matriks:
        print(baris)

def input_matrix(baris, kolom):
    matrix = []
    for i in range(baris):
        row = []
        for j in range(kolom):
            nilai = int(input(f"Masukkan Nilai [{i}][{j}]:"))
            row.append(nilai)
        matrix.append(row)
    return matrix
    
def tampilkan(matrix):
    for row in matrix:
        print(row)
            
def penjumlahan(A, B):
    hasil =[]
    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] + B[i][j])
        hasil.append(row)
    return hasil
    
def pengurangan(A, B):
    hasil =[]
    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] - B[i][j])
        hasil.append(row)
    return hasil    
    
def perkalian (A, B):
    hasil = []
    for i in range (len(A)):
        row = []
        for j in range (len(B[0])):
            total = 0
            for k in range(len(B)):
                total += A[i][k] * B[k][j]
            row.append(total)
                
        hasil.append(row)
    return hasil
        
        
while True:
    print("\n=== Menu Matrix===")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("0. Exit")
    
    pilihan =input("Pilih Menu: ")
    
    if pilihan == "0":
        print("Program Selesai")
        break
    
    baris = int(input("Masukkan jumlah baris:"))
    kolom = int(input("Masukkan jumlah kolom: "))
    
    print("\ninput Matrix A")
    A = input_matrix(baris, kolom)
    
    print("\ninput Matrix B")
    B = input_matrix(baris, kolom)
    
    if pilihan == "1":
        print("\nHasil Penjumlahan:")
        tampilkan(penjumlahan(A, B))
        
    elif pilihan == "2":
        print("\nHasil Pengurangan:")
        tampilkan(pengurangan(A, B))
        
    elif pilihan == "3":
        print("\nHasil Perkalian:")
        tampilkan(perkalian(A, B))
        
    else:
        print("Pilihan tidak valid. Silakan pilih menu yang tersedia.") 
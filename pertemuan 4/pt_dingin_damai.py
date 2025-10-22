print("======== Tugas Pertemuan 4 =========")

# Input data karyawan
Nama_karyawan = input('Masukkan Nama Karyawan: ')
Gol_jabatan = input('Pilih Jabatan [1/2/3]: ')
Pendidikan = input('Pilih pendidikan [SMA/D1/D3/S1]: ').upper()
Jam_kerja = int(input('Masukkan jam kerja: '))

# Gaji pokok tetap
gaji_pokok = 300000

# Tunjangan Jabatan
tunj_jabatan = 0
if Gol_jabatan == '1':
    tunj_jabatan = 0.05 * gaji_pokok
elif Gol_jabatan == '2':
    tunj_jabatan = 0.10 * gaji_pokok
elif Gol_jabatan == '3':
    tunj_jabatan = 0.15 * gaji_pokok
else:
    print('Golongan jabatan tidak valid!')

# Tunjangan Pendidikan
tunj_pendidikan = 0
if Pendidikan == 'SMA':
    tunj_pendidikan = 0.025 * gaji_pokok
elif Pendidikan == 'D1':
    tunj_pendidikan = 0.05 * gaji_pokok  # Sesuai soal!
elif Pendidikan == 'D3':
    tunj_pendidikan = 0.20 * gaji_pokok
elif Pendidikan == 'S1':
    tunj_pendidikan = 0.30 * gaji_pokok
else:
    print('Pendidikan tidak valid!')

# Hitung lembur
lembur = 0
if Jam_kerja > 8:
    lembur = (Jam_kerja - 8) * 3500

# Total gaji
total_gaji = gaji_pokok + tunj_jabatan + tunj_pendidikan + lembur

# Output hasil
print('\n======== Rincian Gaji Karyawan =========')
print(f'Nama Karyawan        : {Nama_karyawan}')
print(f'Golongan Jabatan     : {Gol_jabatan}')
print(f'Tingkat Pendidikan   : {Pendidikan}')
print(f'Jam Kerja            : {Jam_kerja} jam')
print(f'Gaji Pokok           : Rp {gaji_pokok:,.0f}')
print(f'Tunjangan Jabatan    : Rp {tunj_jabatan:,.0f}')
print(f'Tunjangan Pendidikan : Rp {tunj_pendidikan:,.0f}')
print(f'Honor Lembur         : Rp {lembur:,.0f}')
print(f'Total Gaji           : Rp {total_gaji:,.0f}')
print('========================================')

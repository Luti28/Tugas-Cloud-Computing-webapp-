from flask import Flask, render_template

# Inisialisasi aplikasi Flask
app = Flask(__name__)

# Membuat rute untuk halaman utama ('/')
@app.route('/')
def halaman_utama():
    # Fungsi ini sekarang hanya bertugas untuk menampilkan file index.html
    # dari folder 'templates'. Tidak ada data yang perlu dikirim.
    return render_template('tampilanui.html')

# Bagian ini agar aplikasi bisa dijalankan langsung dari terminal
if __name__ == '__main__':
    app.run(debug=True)
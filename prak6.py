
import tkinter as tk
from tkinter import messagebox

def hasil_prediksi():
    hasil_label.config(text="Prodi Pilihan: Teknologi Informasi")

root = tk.Tk()
root.title("Aplikasi Prediksi Prodi Pilihan")
root.geometry("400x600")  

L1 = tk.Label(root, text="Aplikasi Prediksi Prodi Pilihan", font=("Times new Roman", 14, "bold"))
L1.pack(pady=10)

frame= tk.Frame(root)
frame.pack(pady=10)

entry_nilai = []
for i in range(10):
    label = tk.Label(frame, text=f"Nilai Mata Pelajaran {i+1}")
    label.grid(row=i, column=0, padx=5, pady=5, sticky="w")
    ent = tk.Entry(frame, width=10)
    ent.grid(row=i, column=1, padx=5, pady=5)
    entry_nilai.append(ent)

btn_hasil = tk.Button(root, text="Hasil Prediksi", command=hasil_prediksi)
btn_hasil.pack(pady=10)

hasil_label = tk.Label(root, text="", font=("Times new roman", 12))
hasil_label.pack(pady=10)

root.mainloop()





    
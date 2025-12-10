import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import re

class KasarDetectorAutomata:
    def __init__(self):
      
        self.kata_kasar = [
            'anjing', 'babi', 'bangsat', 'tolol', 'goblok', 
            'bodoh', 'idiot', 'kampret', 'bajingan', 'sialan',
            'bangke', 'asu', 'jancok', 'kontol', 'memek',
            'tai', 'puki', 'ngentot', 'brengsek', 'setan'
        ]
        
     
        self.patterns = self._build_patterns()
    
    def _build_patterns(self):
   
        patterns = []
        for kata in self.kata_kasar:
          
            pattern = ''.join([f'[{c}{c.upper()}]' for c in kata])
            patterns.append((kata, re.compile(r'\b' + pattern + r'\b')))
        return patterns
    
    def detect(self, text):

        hasil = []
        text_lower = text.lower()
        
        for kata, pattern in self.patterns:
            matches = pattern.finditer(text)
            for match in matches:
                posisi = match.start()
                hasil.append({
                    'kata': match.group(),
                    'kategori': kata,
                    'posisi': posisi,
                    'baris': text[:posisi].count('\n') + 1
                })
        
        return hasil

class KasarDetectorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Detector Kata Kasar - Finite Automata")
        self.root.geometry("900x700")
        self.root.configure(bg='#2c3e50')
        
        self.automata = KasarDetectorAutomata()
        self.setup_gui()
    
    def setup_gui(self):

        header_frame = tk.Frame(self.root, bg='#34495e', pady=15)
        header_frame.pack(fill='x')
        
        title_label = tk.Label(
            header_frame, 
            text="🔍 DETECTOR KATA KASAR",
            font=('Arial', 20, 'bold'),
            bg='#34495e',
            fg='white'
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            header_frame,
            text="Menggunakan Finite Automata",
            font=('Arial', 10),
            bg='#34495e',
            fg='#ecf0f1'
        )
        subtitle_label.pack()

        main_frame = tk.Frame(self.root, bg='#2c3e50')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)

        input_frame = tk.LabelFrame(
            main_frame,
            text=" Input Teks ",
            font=('Arial', 12, 'bold'),
            bg='#34495e',
            fg='white',
            padx=10,
            pady=10
        )
        input_frame.pack(fill='both', expand=True, pady=(0, 10))
        
        self.input_text = scrolledtext.ScrolledText(
            input_frame,
            height=10,
            font=('Consolas', 11),
            wrap=tk.WORD,
            bg='#ecf0f1',
            fg='#2c3e50',
            insertbackground='#2c3e50'
        )
        self.input_text.pack(fill='both', expand=True)

        button_frame = tk.Frame(main_frame, bg='#2c3e50')
        button_frame.pack(pady=10)
        
        self.detect_button = tk.Button(
            button_frame,
            text="🔎 DETEKSI KATA KASAR",
            font=('Arial', 12, 'bold'),
            bg='#e74c3c',
            fg='white',
            padx=20,
            pady=10,
            cursor='hand2',
            command=self.process_detection
        )
        self.detect_button.pack(side='left', padx=5)
        
        self.clear_button = tk.Button(
            button_frame,
            text="🗑️ CLEAR",
            font=('Arial', 12, 'bold'),
            bg='#95a5a6',
            fg='white',
            padx=20,
            pady=10,
            cursor='hand2',
            command=self.clear_all
        )
        self.clear_button.pack(side='left', padx=5)

        result_frame = tk.LabelFrame(
            main_frame,
            text=" Hasil Deteksi ",
            font=('Arial', 12, 'bold'),
            bg='#34495e',
            fg='white',
            padx=10,
            pady=10
        )
        result_frame.pack(fill='both', expand=True)

        columns = ('No', 'Kata Terdeteksi', 'Kategori', 'Posisi', 'Baris')
        self.tree = ttk.Treeview(result_frame, columns=columns, show='headings', height=8)

        self.tree.heading('No', text='No')
        self.tree.heading('Kata Terdeteksi', text='Kata Terdeteksi')
        self.tree.heading('Kategori', text='Kategori')
        self.tree.heading('Posisi', text='Posisi')
        self.tree.heading('Baris', text='Baris')

        self.tree.column('No', width=50, anchor='center')
        self.tree.column('Kata Terdeteksi', width=150, anchor='center')
        self.tree.column('Kategori', width=150, anchor='center')
        self.tree.column('Posisi', width=80, anchor='center')
        self.tree.column('Baris', width=80, anchor='center')

        scrollbar = ttk.Scrollbar(result_frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')

        self.status_label = tk.Label(
            main_frame,
            text="Status: Siap untuk deteksi",
            font=('Arial', 10),
            bg='#2c3e50',
            fg='#ecf0f1',
            anchor='w'
        )
        self.status_label.pack(fill='x', pady=(10, 0))
        
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Treeview', 
                       background='#ecf0f1',
                       foreground='#2c3e50',
                       fieldbackground='#ecf0f1',
                       font=('Arial', 10))
        style.configure('Treeview.Heading',
                       background='#3498db',
                       foreground='white',
                       font=('Arial', 10, 'bold'))
    
    def process_detection(self):
        
        text = self.input_text.get('1.0', tk.END).strip()
        
        if not text:
            messagebox.showwarning("Peringatan", "Masukkan teks terlebih dahulu!")
            return
        
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        self.status_label.config(text="Status: Memproses...", fg='#f39c12')
        self.root.update()
        hasil = self.automata.detect(text)
        
        if hasil:
            for idx, item in enumerate(hasil, 1):
                self.tree.insert('', 'end', values=(
                    idx,
                    item['kata'],
                    item['kategori'],
                    item['posisi'],
                    item['baris']
                ))
            
            self.status_label.config(
                text=f"Status: Ditemukan {len(hasil)} kata kasar!",
                fg='#e74c3c'
            )
            messagebox.showwarning(
                "Kata Kasar Terdeteksi!", 
                f"Ditemukan {len(hasil)} kata kasar dalam teks!"
            )
        else:
            self.status_label.config(
                text="Status: Tidak ada kata kasar terdeteksi",
                fg='#27ae60'
            )
            messagebox.showinfo(
                "Hasil Deteksi",
                "Tidak ada kata kasar yang terdeteksi dalam teks!"
            )
    
    def clear_all(self):
        self.input_text.delete('1.0', tk.END)
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.status_label.config(text="Status: Siap untuk deteksi", fg='#ecf0f1')

def main():
    root = tk.Tk()
    app = KasarDetectorGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
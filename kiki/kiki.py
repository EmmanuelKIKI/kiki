import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from organizer import previsualiser, organiser

# ── Palette de couleurs ───────────────────────────────────────────────────────
BG_MAIN      = "#eaf4fb"   # bleu très clair (fond principal)
BG_CARD      = "#ffffff"   # blanc cassé (zones internes)
BG_HEADER    = "#d0eaf8"   # bleu clair doux (en-tête)
ACCENT       = "#4aa8d8"   # bleu principal (boutons primaires)
ACCENT_HOVER = "#3592c0"
BTN_SEC      = "#b8d9ee"   # bleu pâle (boutons secondaires)
BTN_SEC_TXT  = "#1a5276"
TEXT_DARK    = "#1a3a4a"   # texte principal
TEXT_MUTED   = "#5d8aa0"   # texte secondaire
SUCCESS      = "#2ecc71"
ROW_ALT      = "#f0f8fd"   # ligne alternée tableau


class KikiApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Kiki — File Organizer")
        self.root.geometry("720x580")
        self.root.resizable(True, True)
        self.root.configure(bg=BG_MAIN)

        self.dossier_var = tk.StringVar(value="Aucun dossier sélectionné")
        self.mouvements = []

        self._build_ui()

    # ── Construction UI ───────────────────────────────────────────────────────

    def _build_ui(self):
        # ─ En-tête ─
        header = tk.Frame(self.root, bg=BG_HEADER, pady=18)
        header.pack(fill="x")

        tk.Label(
            header,
            text="🗂️  Kiki",
            font=("Segoe UI", 26, "bold"),
            bg=BG_HEADER,
            fg=ACCENT,
        ).pack()

        tk.Label(
            header,
            text="Organise tes fichiers en un clic",
            font=("Segoe UI", 10),
            bg=BG_HEADER,
            fg=TEXT_MUTED,
        ).pack(pady=(2, 0))

        # ─ Zone de sélection ─
        frame_sel = tk.Frame(self.root, bg=BG_MAIN, pady=14)
        frame_sel.pack(fill="x", padx=30)

        btn_choisir = tk.Button(
            frame_sel,
            text="📁  Choisir un dossier",
            command=self._choisir_dossier,
            bg=ACCENT,
            fg="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=16,
            pady=9,
            cursor="hand2",
            activebackground=ACCENT_HOVER,
            activeforeground="white",
        )
        btn_choisir.pack(side="left")

        self.lbl_dossier = tk.Label(
            frame_sel,
            textvariable=self.dossier_var,
            font=("Segoe UI", 9),
            bg=BG_MAIN,
            fg=TEXT_MUTED,
            anchor="w",
            wraplength=430,
        )
        self.lbl_dossier.pack(side="left", padx=14, fill="x", expand=True)

        # ─ Bouton prévisualiser ─
        btn_preview = tk.Button(
            self.root,
            text="🔍  Prévisualiser",
            command=self._previsualiser,
            bg=BTN_SEC,
            fg=BTN_SEC_TXT,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=16,
            pady=8,
            cursor="hand2",
            activebackground="#a0cbe3",
            activeforeground=BTN_SEC_TXT,
        )
        btn_preview.pack()

        # ─ Compteur ─
        self.lbl_count = tk.Label(
            self.root,
            text="",
            font=("Segoe UI", 9, "italic"),
            bg=BG_MAIN,
            fg=TEXT_MUTED,
        )
        self.lbl_count.pack(pady=(6, 0))

        # ─ Tableau ─
        frame_table = tk.Frame(self.root, bg=BG_CARD, bd=1, relief="solid")
        frame_table.pack(padx=30, pady=(8, 0), fill="both", expand=True)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Kiki.Treeview",
            background=BG_CARD,
            foreground=TEXT_DARK,
            fieldbackground=BG_CARD,
            rowheight=26,
            font=("Segoe UI", 9),
            borderwidth=0,
        )
        style.configure(
            "Kiki.Treeview.Heading",
            background=BG_HEADER,
            foreground=TEXT_DARK,
            font=("Segoe UI", 9, "bold"),
            relief="flat",
        )
        style.map("Kiki.Treeview", background=[("selected", "#c2e0f4")])

        cols = ("Fichier", "Catégorie")
        self.tree = ttk.Treeview(frame_table, columns=cols, show="headings", style="Kiki.Treeview")
        self.tree.heading("Fichier", text="Fichier")
        self.tree.heading("Catégorie", text="→  Catégorie")
        self.tree.column("Fichier", width=400)
        self.tree.column("Catégorie", width=180)
        self.tree.tag_configure("alt", background=ROW_ALT)

        scrollbar = ttk.Scrollbar(frame_table, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # ─ Bouton exécuter ─
        self.btn_exec = tk.Button(
            self.root,
            text="🚀  Exécuter l'organisation",
            command=self._executer,
            bg=SUCCESS,
            fg="white",
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            padx=22,
            pady=11,
            cursor="hand2",
            state="disabled",
            activebackground="#27ae60",
            activeforeground="white",
        )
        self.btn_exec.pack(pady=16)

    # ── Actions ───────────────────────────────────────────────────────────────

    def _choisir_dossier(self):
        chemin = filedialog.askdirectory(title="Choisir un dossier à organiser")
        if chemin:
            self.dossier_var.set(chemin)
            self.mouvements = []
            self._vider_table()
            self.btn_exec.config(state="disabled")
            self.lbl_count.config(text="")

    def _previsualiser(self):
        dossier = self.dossier_var.get()
        if dossier == "Aucun dossier sélectionné":
            messagebox.showwarning("Attention", "Veuillez d'abord choisir un dossier.")
            return

        self.mouvements = previsualiser(dossier)
        self._vider_table()

        if not self.mouvements:
            messagebox.showinfo("Info", "Aucun fichier trouvé dans ce dossier.")
            self.lbl_count.config(text="")
            return

        for i, m in enumerate(self.mouvements):
            tag = "alt" if i % 2 == 1 else ""
            self.tree.insert("", "end", values=(m["fichier"], m["categorie"]), tags=(tag,))

        n = len(self.mouvements)
        self.lbl_count.config(text=f"{n} fichier{'s' if n > 1 else ''} à organiser")
        self.btn_exec.config(state="normal")

    def _executer(self):
        if not self.mouvements:
            return

        n = len(self.mouvements)
        ok = messagebox.askyesno(
            "Confirmation",
            f"Organiser {n} fichier{'s' if n > 1 else ''} ?\n\nLes fichiers seront déplacés dans des sous-dossiers.",
        )
        if not ok:
            return

        dossier = self.dossier_var.get()
        log = organiser(dossier, self.mouvements)

        messagebox.showinfo(
            "✅ Terminé !",
            f"{len(log)} fichier{'s' if len(log) > 1 else ''} organisé{'s' if len(log) > 1 else ''} avec succès !\n\n"
            + "\n".join(log[:12])
            + ("\n…" if len(log) > 12 else ""),
        )

        self._vider_table()
        self.mouvements = []
        self.btn_exec.config(state="disabled")
        self.lbl_count.config(text="")

    def _vider_table(self):
        for item in self.tree.get_children():
            self.tree.delete(item)


# ── Lancement ─────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    root = tk.Tk()
    app = KikiApp(root)
    root.mainloop()

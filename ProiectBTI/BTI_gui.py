"""
Interfață grafică Tkinter pentru aplicația de codificare CRC-8.
"""

import tkinter as tk
from tkinter import messagebox, scrolledtext

from BTI_core import POLYNOMIAL, compute_crc8, validate_inputs, verify_crc8


class CRC8App(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Codificator CRC-8 | BTI")
        self.geometry("680x540")
        self.resizable(False, False)
        self.configure(padx=16, pady=16)

        self._build_ui()

    def _build_ui(self) -> None:
        title = tk.Label(
            self,
            text="Aplicație de Codificare CRC-8",
            font=("Segoe UI", 16, "bold"),
        )
        title.pack(anchor="w")

        subtitle = tk.Label(
            self,
            text=f"Polinom generator: x^8 + x^2 + x + 1  ({POLYNOMIAL} / 0x07)",
            font=("Segoe UI", 10),
            fg="#444444",
        )
        subtitle.pack(anchor="w", pady=(0, 14))

        form = tk.Frame(self)
        form.pack(fill="x", pady=(0, 10))

        tk.Label(form, text="Dimensiunea șirului (nr. biți):", font=("Segoe UI", 10)).grid(
            row=0, column=0, sticky="w", pady=4
        )
        self.length_entry = tk.Entry(form, width=15, font=("Consolas", 11))
        self.length_entry.grid(row=0, column=1, sticky="w", padx=(10, 0), pady=4)
        self.length_entry.insert(0, "8")

        tk.Label(form, text="Șirul de biți (0 și 1):", font=("Segoe UI", 10)).grid(
            row=1, column=0, sticky="w", pady=4
        )
        self.bits_entry = tk.Entry(form, width=42, font=("Consolas", 11))
        self.bits_entry.grid(row=1, column=1, sticky="w", padx=(10, 0), pady=4)
        self.bits_entry.insert(0, "10110011")

        btn_frame = tk.Frame(self)
        btn_frame.pack(fill="x", pady=(4, 12))

        tk.Button(
            btn_frame,
            text="Calculează CRC-8",
            command=self.on_calculate,
            bg="#1a73e8",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            padx=14,
            pady=6,
            relief="flat",
        ).pack(side="left")

        tk.Button(
            btn_frame,
            text="Resetează",
            command=self.on_clear,
            font=("Segoe UI", 10),
            padx=12,
            pady=6,
        ).pack(side="left", padx=(8, 0))

        result_box = tk.LabelFrame(self, text="Rezultatul codificării", padx=12, pady=10)
        result_box.pack(fill="x", pady=(0, 12))

        self.crc_var = tk.StringVar(value="-")
        self.encoded_var = tk.StringVar(value="-")
        self.verify_var = tk.StringVar(value="-")

        tk.Label(result_box, text="Cod CRC-8:", font=("Segoe UI", 10, "bold")).grid(
            row=0, column=0, sticky="w"
        )
        tk.Label(result_box, textvariable=self.crc_var, font=("Consolas", 11), fg="#0b57d0").grid(
            row=0, column=1, sticky="w", padx=(10, 0)
        )

        tk.Label(result_box, text="Mesaj codificat:", font=("Segoe UI", 10, "bold")).grid(
            row=1, column=0, sticky="w", pady=(6, 0)
        )
        tk.Label(result_box, textvariable=self.encoded_var, font=("Consolas", 11)).grid(
            row=1, column=1, sticky="w", padx=(10, 0), pady=(6, 0)
        )

        tk.Label(result_box, text="Verificare integritate:", font=("Segoe UI", 10, "bold")).grid(
            row=2, column=0, sticky="w", pady=(6, 0)
        )
        tk.Label(result_box, textvariable=self.verify_var, font=("Segoe UI", 10)).grid(
            row=2, column=1, sticky="w", padx=(10, 0), pady=(6, 0)
        )

        tk.Label(self, text="Pașii împărțirii modulo-2 (XOR):", font=("Segoe UI", 10, "bold")).pack(
            anchor="w"
        )
        self.steps_text = scrolledtext.ScrolledText(
            self, height=11, font=("Consolas", 9), state="disabled"
        )
        self.steps_text.pack(fill="both", expand=True, pady=(4, 0))

    def on_calculate(self) -> None:
        try:
            _, valid_bits = validate_inputs(self.length_entry.get(), self.bits_entry.get())
        except ValueError as err:
            messagebox.showerror("Date invalide", str(err))
            return

        result = compute_crc8(valid_bits)
        encoded = str(result["encoded"])
        is_valid = verify_crc8(encoded)

        self.crc_var.set(f"{result['crc_bits']}  ({result['crc_hex']})")
        self.encoded_var.set(encoded)
        self.verify_var.set("VALID (rest 00000000)" if is_valid else "INVALID")

        steps = result["steps"]
        self.steps_text.configure(state="normal")
        self.steps_text.delete("1.0", tk.END)
        if steps:
            self.steps_text.insert(tk.END, "\n".join(steps))  # type: ignore[arg-type]
        else:
            self.steps_text.insert(tk.END, "Nicio operație XOR necesară (toți biții de date sunt 0).")
        self.steps_text.configure(state="disabled")

    def on_clear(self) -> None:
        self.length_entry.delete(0, tk.END)
        self.bits_entry.delete(0, tk.END)
        self.crc_var.set("-")
        self.encoded_var.set("-")
        self.verify_var.set("-")
        self.steps_text.configure(state="normal")
        self.steps_text.delete("1.0", tk.END)
        self.steps_text.configure(state="disabled")


if __name__ == "__main__":
    app = CRC8App()
    app.mainloop()

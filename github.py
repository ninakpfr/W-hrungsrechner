import tkinter as tk

umrechnungsfaktor = {
    "Yen": 145,
    "US-Dollar": 1.1, 
    "Schwedische Kronen": 11
}

def umrechnen():
    try:
        euro = float(eingabe.get())
        ergebnis_text = ""
        for währung, kurs in umrechnungsfaktor.items():
            ergebnis_text += f"{euro} Euro = {euro * kurs:.2f} {währung}\n"
        ergebnis_label.config(text=ergebnis_text)
    except ValueError:
        ergebnis_label.config(text="Bitte eine Zahl eingeben!")


fenster = tk.Tk()
fenster.title("Währungsrechner")
fenster.geometry("400x200")

tk.Label(fenster, text="Betrag in Euro:").pack()
eingabe = tk.Entry(fenster)
eingabe.pack()

tk.Button(fenster, text="Umrechnen", command=umrechnen).pack()

ergebnis_label = tk.Label(fenster, text="")
ergebnis_label.pack()

fenster.mainloop()

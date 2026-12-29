# Codificator CRC-8 (Bazele Tehnologiei Informației)

Aplicație Python care implementează algoritmul **CRC-8** (Cyclic Redundancy Check) cu polinomul generator `x^8 + x^2 + x + 1` (`100000111` / `0x07`).

## Funcționalități
- Specificarea dimensiunii șirului de biți
- Introducerea și validarea șirului de biți (`0` și `1`)
- Calculul codului CRC-8 (binar și hexazecimal) și afișarea mesajului codificat
- Afișarea pas cu pas a operațiilor modulo-2 (XOR)
- Verificarea integrității mesajului codificat

## Rulare
```bash
# Interfața grafică
python BTI_gui.py

# Varianta în linia de comandă
python BTI_core.py

# Teste automate
python -m unittest test_Proiect.py

- **Etape concrete:** explicarea împărțirii modulo-2 (CRC-8), schița de cod/teste,
					adaptarea la Python 3.9 în Visual Studio și organizarea commit-urilor.
- **Verificare finală:** testat local (`unittest` + `BTI_gui.py`), repository public pe GitHub,
						pregătit pentru videoclipul demonstrativ (termen limită: 22 ianuarie 2027).

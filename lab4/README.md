# Laboratorul 4 — DES, varianta 23

23 mod 11 = 1, deci sarcina 2.1 cere calculul lui K+ (PC-1) dintr-o cheie
DES de opt caractere. Programul afișează tabelul și toate extragerile de biți.

```sh
python3 des_pc1.py
python3 -m unittest -v test_des_pc1.py
pdflatex report.tex  # de două ori pentru cuprins
```

Exemplu din raport: `SECUR123` → `001FE0FD50A009`.

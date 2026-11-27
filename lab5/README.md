# Laboratorul 5 — criptografie cu chei publice

Mesajul este `Tacu Igor`, codificat ca ASCII hex `546163752049676F72` și
zecimal `1556544083617506619250`. `p.txt` păstrează numărul prim din
îndrumar (grupul ffdhe2048, g = 2).

```sh
uv sync                             # din rădăcina proiectului
cd lab5
../.venv/bin/python public_key_lab.py                # generează rezultate noi în results_new.json
../.venv/bin/python -m unittest -v test_public_key_lab.py
pdflatex report.tex                      # de două ori pentru cuprins
```

`results.json` este exemplul fix folosit în raport. Scriptul `wolfram.wl`
implementează formulele pentru Mathematica/Wolfram Language și poate fi
rulat cu `wolframscript -file wolfram.wl` într-un mediu cu Wolfram instalat.
Scriptul generează chei noi, astfel încât numerele lui diferă de cele din
raport. Aici nu a fost disponibil un motor Wolfram pentru executarea lui.

Valorile private din `results.json` sunt doar date de laborator, publicate
pentru verificarea calculelor. Nu le folosiți în alte aplicații.

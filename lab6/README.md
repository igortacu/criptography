# Laboratorul 6 — funcții hash și semnături digitale

Varianta 23 dă indicele `(23 mod 24) + 1 = 24`, deci **HAVAL-256/4** pentru
ambele sarcini. Mesajul este conținutul exact al `../lab2/plaintext_v23.txt`
(3772 octeți). RSA are modul de 3072 biți; ElGamal folosește parametrii din
îndrumar, păstrați în `../lab5/p.txt`.

```sh
uv sync                             # instalează cryptography în .venv
make -C lab6                         # compilează utilitarul HAVAL
.venv/bin/python lab6/signatures.py verify
make -C lab6 test                    # folosește .venv/bin/python
.venv/bin/python lab6/signatures.py generate --results lab6/results_new.json
cd lab6 && pdflatex report.tex && pdflatex report.tex
```

`results.json` conține toate valorile numerice folosite în raport. `wolfram.wl`
reproduce calculele RSA și ElGamal în Wolfram Language, dar nu a fost executat
local, deoarece nu există un motor Wolfram instalat. Calculele au fost produse
și verificate cu Python și C++.

`vendor/haval.h` și `vendor/haval.hpp` provin din
[implementarea HAVAL a lui Mike Gelfand](https://github.com/mikedld/haval),
commit `13f7e4a08fa813a6d554bc63607b58cd4dcd7420`, licență BSD-3-Clause
(`vendor/LICENSE`). Binarul compilat este ignorat de Git.

Cheile private și numărul temporar din `results.json` sunt numai date didactice.

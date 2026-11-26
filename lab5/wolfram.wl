(* Laboratorul 5. Rulare: wolframscript -file wolfram.wl
   Generează un exemplu nou la fiecare rulare. *)

SetDirectory[DirectoryName[$InputFileName]];
p = ToExpression[StringTrim[Import["p.txt", "Text"]]];
g = 2;
qGroup = Quotient[p - 1, 2];
message = "Tacu Igor";
ascii = ToCharacterCode[message];
hex = StringJoin[IntegerString[#, 16, 2] & /@ ascii];
m = FromDigits[ascii, 256];

Print["Mesaj: ", message];
Print["ASCII decimal per caracter: ", ascii];
Print["ASCII hexadecimal: ", ToUpperCase[hex]];
Print["m decimal: ", m];

(* RSA: două numere prime de câte 1024 biți; repetăm până când n are 2048. *)
e = 65537;
While[True,
  rsaP = RandomPrime[{2^1023, 2^1024 - 1}];
  rsaQ = RandomPrime[{2^1023, 2^1024 - 1}];
  n = rsaP*rsaQ;
  phi = (rsaP - 1)*(rsaQ - 1);
  If[rsaP != rsaQ && IntegerLength[n, 2] == 2048 &&
     CoprimeQ[e, phi], Break[]];
];
d = PowerMod[e, -1, phi];
rsaCipher = PowerMod[m, e, n];
rsaPlain = PowerMod[rsaCipher, d, n];
Print["RSA p=", rsaP, " q=", rsaQ, " n=", n];
Print["RSA phi=", phi, " e=", e, " d=", d];
Print["RSA cipher=", rsaCipher, " decrypted=", rsaPlain];
Print["RSA text=", FromCharacterCode[IntegerDigits[rsaPlain, 256, Length[ascii]]]];

(* ElGamal pe grupul ffdhe2048 din îndrumar. *)
x = RandomInteger[{2^255, 2^256 - 1}];
k = RandomInteger[{2^255, 2^256 - 1}];
y = PowerMod[g, x, p];
c1 = PowerMod[g, k, p];
shared = PowerMod[y, k, p];
c2 = Mod[m*shared, p];
elgamalPlain = Mod[c2*PowerMod[PowerMod[c1, x, p], -1, p], p];
Print["ElGamal x=", x, " y=", y, " k=", k];
Print["ElGamal c1=", c1, " c2=", c2, " decrypted=", elgamalPlain];
Print["ElGamal text=", FromCharacterCode[IntegerDigits[elgamalPlain, 256, Length[ascii]]]];

(* Diffie-Hellman: Alice și Bob obțin același secret; Hash îl reduce la 256 biți. *)
a = RandomInteger[{2^255, 2^256 - 1}];
b = RandomInteger[{2^255, 2^256 - 1}];
publicA = PowerMod[g, a, p];
publicB = PowerMod[g, b, p];
secretA = PowerMod[publicB, a, p];
secretB = PowerMod[publicA, b, p];
If[secretA != secretB, Abort[]];
aesKey = Hash[ByteArray[IntegerDigits[secretA, 256, 256]], "SHA256", "HexString"];
Print["DH a=", a, " b=", b, " A=", publicA, " B=", publicB];
Print["DH secret=", secretA];
Print["Cheia AES-256 (hex)=", aesKey];

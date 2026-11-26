(* Laboratory 6: reproduce and verify the saved numerical example in Wolfram Language.
   HAVAL-256/4 was calculated from the exact lab2 file by haval_cli;
   results.json carries its hexadecimal and decimal representations. *)
SetDirectory[DirectoryName[$InputFileName]];
data = Import["results.json", "RawJSON"];
toInt[s_] := If[IntegerQ[s], s, ToExpression[s]];
h = toInt[data["hash_decimal"]];
If[h != FromDigits[data["hash_hex"], 16], Print["Hash conversion failed"]; Exit[1]];

rsa = data["rsa"];
pR = toInt[rsa["p"]]; qR = toInt[rsa["q"]];
n = toInt[rsa["n"]]; e = toInt[rsa["e"]]; d = toInt[rsa["d"]];
phi = (pR - 1) (qR - 1);
sigma = PowerMod[h, d, n];
rsaOK = n == pR qR && IntegerLength[n, 2] >= 3072 &&
  Mod[e d, phi] == 1 && sigma == toInt[rsa["signature"]] &&
  PowerMod[sigma, e, n] == h;
Print["RSA n bits: ", IntegerLength[n, 2]];
Print["RSA signature valid: ", rsaOK];

el = data["elgamal"];
p = toInt[el["p"]]; g = toInt[el["g"]];
x = toInt[el["x"]]; y = toInt[el["y"]];
k = toInt[el["k"]]; r = toInt[el["r"]]; s = toInt[el["s"]];
kInverse = PowerMod[k, -1, p - 1];
left = PowerMod[g, h, p];
right = Mod[PowerMod[y, r, p] PowerMod[r, s, p], p];
elOK = IntegerLength[p, 2] == 2048 && y == PowerMod[g, x, p] &&
  GCD[k, p - 1] == 1 && kInverse == toInt[el["k_inverse"]] &&
  r == PowerMod[g, k, p] && s == Mod[(h - x r) kInverse, p - 1] &&
  left == right;
Print["ElGamal signature valid: ", elOK];
If[!TrueQ[rsaOK && elOK], Exit[1]];

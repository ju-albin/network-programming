import base64
import math
import random
import zlib

def textToByteArray(txt, encoding="ASCII"):
    try:
        converted = bytearray(txt, encoding)
    except Exception as e:
        print(e, "\n")
        return

    print(f"Före: {txt} (längd {len(txt)})")
    print(f"Efter ({encoding}): {converted} (längd {len(converted)} bytes)")
    print("Värden:", list(converted))
    print()



# 9.1 Teckenkodning
textToByteArray("ABC abc")
textToByteArray("ÅÄÖ")
textToByteArray("ÅÄÖ", "LATIN-1")
textToByteArray("ÅÄÖ", "utf-8")



# 9.2.1 Läs fil och konvertera
with open("exempeltext.txt", "r", encoding="LATIN-1") as f:
    txt = f.read()

byteArr = bytearray(txt, "utf-8")
print(f"Antal tecken i txt: {len(txt)}")
print(f"Antal tecken i byteArr (UTF-8): {len(byteArr)}")



# 9.2.2 Histogram, sannolikhet och entropi
def makeHisto(data):
    histo = [0] * 256
    for b in data:
        histo[b] += 1
    return histo

def makeProb(histo):
    total = sum(histo)
    if total == 0:
        return [0.0] * len(histo)
    return [count / total for count in histo]

def entropi(prob):
    h = 0.0
    for p in prob:
        if p > 0.0:
            h += p * math.log2(1.0 / p)
    return h

histo = makeHisto(byteArr)
prob = makeProb(histo)
h = entropi(prob)
min_bytes = (len(byteArr) * h) / 8

print(f"Entropi: {h:.4f} bitar/symbol")
print(f"Minsta teoretiska storlek (minneslös källa): {min_bytes:.2f} bytes")



# 9.2.3 Blanda kopian och kontrollera att orginalet är oförändrat
theCopy = byteArr.copy()
random.shuffle(theCopy)
print("Är byteArr förändrad?", byteArr != theCopy)



# 9.2.4 Komprimera med zlib
copy_code = zlib.compress(theCopy)
orig_code = zlib.compress(byteArr)

bps_copy = (len(copy_code) * 8) / len(theCopy)
bps_orig = (len(orig_code) * 8) / len(byteArr)

print(
    f"theCopy komprimerad: {len(copy_code)} bytes ({len(copy_code)*8} bitar) ->"
    f" {bps_copy:.4f} bitar/symbol"
)
print(
    f"byteArr komprimerad: {len(orig_code)} bytes ({len(orig_code)*8} bitar) ->"
    f" {bps_orig:.4f} bitar/symbol"
)
print(
    f"Jämförelse (bitar/symbol): entropi={h:.4f}, theCopy={bps_copy:.4f},"
    f" byteArr={bps_orig:.4f}\n"
)



# 9.2.5 Repetitivt test
t1 = """I hope this lab never ends because
it is so incredibly thrilling!"""
t10 = 10 * t1

t1_comp = zlib.compress(t1.encode("utf-8"))
t10_comp = zlib.compress(t10.encode("utf-8"))

print(f"t1:  {len(t1.encode('utf-8'))} bytes -> {len(t1_comp)} bytes")
print(f"t10: {len(t10.encode('utf-8'))} bytes -> {len(t10_comp)} bytes")
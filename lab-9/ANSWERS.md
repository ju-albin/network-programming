# 1c
Length before conversion: 29091

Length after conversion: 30390

Difference comes from the LATIN-1 to UTF-8 format, one character may become 2 since for example å, ä and ö takes 1 byte in LATIN-1 while it takes two in UTF-8, some special symbols may not even exist in LATIN-1 and take 3-4 bytes in UTF-8
# 2d
The smallest theoretical limit is len(byteArr) * H (Entropy in bits/symbol) which in our case is 17389.723846677112 bytes per symbol

# 4c
Length in bytes (len(code)): 19701 bytes

Length in bits: (len(code) * 8): 157608 bits

Number of source symbols in theCopy: 30390

Compressed size: 5.186179664363277


# 4d
Bits per symbol achieved: 3.3806


# 4e
(a) Data source entropy: 4.5777 bits/symbol

(b) zlib of theCopy: 5.1862 bits/symbol

(c) zlib of byteArr: 3.3806 bits/symbol

Smallest is c: Since byteArr keeps its original order 

Highest is b: random.shuffle destroyed repeated sequences


# 5b
t1: 68 bytes (up from 65 raw bytes; 8.3692 bits/symbol).

t10: 78 bytes (down from 650 raw bytes; 0.9600 bits/symbol).


# 5c
No: t10 has 10× as many symbols (650 vs. 65), but its zip-code is only 78 bytes vs. 68 bytes (~1.15× longer, not 10×).

Why? Since it occurs multiple times it can be compressed alot and turns out to be only 1.15 times longer, not 10 times
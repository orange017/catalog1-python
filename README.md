# Paython wrapper for Catalog1

## Build

```bash
python setup.py install
```


Directory catalog1 contains sources and cmake file.
catalog1/bin already contains DLL library.
To build build for linux or rebuild DLL library run:

```bash
mkdir build && cd build
cmake ..&& cmake --build . && cmake --install .
```

## Usage

```
from catalog1 import sign, jaccard_similarity

s1 = sign(b"AAAAAAAAAAAAAAAAAAAA", 16)
s2 = sign(b"AAAAAAAAAAAAAAAAAAAB", 16)
sim = jaccard_similarity(s1, s2)
```
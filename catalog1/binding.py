# Binding the C library to python:
import ctypes
from ctypes import cdll
import platform
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent

os_name = platform.system()

if os_name == "Windows":
    CATALOG1_LIB = "catalog1.dll"
elif os_name == "Linux":
    CATALOG1_LIB = "libcatalog1.so"
else:
    raise Exception(f"Unsupported operating system: {os_name}")

CATALOG1_LIB_PATH = BASE_DIR / "bin" / CATALOG1_LIB


class Catalog1Sign:
    """
    A class for calling the sign function from libcatalog1
    """

    def __init__(self, lib_name=CATALOG1_LIB):
        # Get the catalog1 sign function:
        self._catalog1_lib = cdll.LoadLibrary(str(CATALOG1_LIB_PATH))
        self._csign = self._catalog1_lib.sign
        # Return value is an integer:
        self._csign.restype = ctypes.c_int32

    def sign(self, data, num_perms):
        """
        Sign data using <num_perms> permutations.
        """
        if len(data) < 4:
            raise Exception('data must be at least of size 4 bytes.')

        arr_perms = ctypes.c_uint32 * num_perms
        # Initialize array for return value:
        # DEBUG print(arr_perms)
        s = arr_perms()
        # DEBUG print(list(s))
        res = self._csign(data, len(data), s, num_perms)
        # DEBUG print(res)
        # DEBUG print(data)
        # DEBUG print(list(s))
        if res != 0:
            raise Exception(
                'Error number: {} when calling sign()'.format(res))

        return list(s)


# Initialize one instance for this module:
c1s = Catalog1Sign(CATALOG1_LIB)


def sign(data, num_perms):
    """
    Sign over data.
    Calls the sign function from libcatalog1.so
    """
    return c1s.sign(data, num_perms)


def jaccard_similarity(s1, s2):
    return len(set(s1) & set(s2)) / len(set(s1) | set(s2))
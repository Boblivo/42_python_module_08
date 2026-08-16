#!/usr/bin/env python3
from importlib import import_module
import sys
from types import ModuleType
from typing import Optional


def module_checker() -> tuple[bool, tuple[Optional[ModuleType],
                                          Optional[ModuleType],
                                          Optional[ModuleType]]]:
    all_imported: bool = True
    pd: Optional[ModuleType] = None
    np: Optional[ModuleType] = None
    matplotlib: Optional[ModuleType] = None
    try:
        pd = import_module("pandas")
        print(f"[OK] pandas ({pd.__version__}) - Data manipulation ready")
    except ImportError:
        print("[KO] pandas module not found. Try 'pip install pandas'")
        all_imported = False
    try:
        np = import_module("numpy")
        print(f"[OK] numpy ({np.__version__}) - Numerical computation ready")
    except ImportError:
        print("[KO] numpy module not found. Try 'pip install numpy'")
        all_imported = False
    try:
        matplotlib = import_module("matplotlib")
        print(f"[OK] matplotlib ({matplotlib.__version__}) - "
              "Visualisation ready")
    except ImportError:
        print("[KO] matplotlib module not found. Try 'pip install matplotlib'")
        all_imported = False
    return (all_imported, (pd, np, matplotlib))


def main() -> None:
    print("\nLOADING STATUS: Loading program ...")
    print("\nChecking dependencies: ")
    all_imported, (pd, np, matplotlib) = module_checker()

    if all_imported:
        print("\nImport success\n")
        
    else:
        print("\nMissing package. Please install all dependencies")
        print("Exiting program ...")


if __name__ == "__main__":
    print(f"workspace : {sys.executable}")
    main()

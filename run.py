import sys

try:
    import pr3
except ImportError as error:
    print(f"[!] Gagal memuat module: {error}")
    sys.exit(1)

if hasattr(pr3, "main"):
    pr3.main()

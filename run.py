import sys

try:
    import pr2
except ImportError as error:
    print(f"[!] Gagal memuat module: {error}")
    sys.exit(1)

if hasattr(pr2, "main"):
    pr2.main()

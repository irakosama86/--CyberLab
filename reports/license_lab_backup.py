import json
import hashlib
from datetime import date

def check_license(filename):
    try:
        with open(filename, "r") as file:
            license_data = json.load(file)

        print("\n=== LICENSE SECURITY LAB ===")
        print("Pemilik:", license_data["owner"])
        print("Produk:", license_data["product"])

        expiry = date.fromisoformat(license_data["expiry"])

        if expiry < date.today():
            print("Status: EXPIRED")
        else:
            print("Status: VALID")

        print("Pemeriksaan selesai.")

    except Exception as error:
        print("Pemeriksaan gagal:", error)

check_license("../tests/license.json")

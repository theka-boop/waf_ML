# Jalankan setelah: python app.py
uji() { echo "\$ payload: $1"; python3 -c 'import json,sys;print(json.dumps({"payload":sys.argv[1]}))' "$1" | curl -s --noproxy 127.0.0.1 -X POST http://127.0.0.1:5000/predict -H "Content-Type: application/json" -d @-; echo; }
uji "nasi goreng spesial"
uji "union jaket pria"
uji "' OR 1=1 --"
uji "<script>alert(1)</script>"
uji "../../../../etc/passwd"

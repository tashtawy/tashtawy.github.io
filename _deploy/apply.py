import base64, io, gzip, tarfile, subprocess

b64 = ""
for p in ("_deploy/p1.b64", "_deploy/p2.b64"):
    b64 += open(p, encoding="utf-8").read()
b64 = "".join(b64.split())
raw = base64.b64decode(b64)
tf = tarfile.open(fileobj=io.BytesIO(gzip.decompress(raw)))
names = tf.getnames()
tf.extractall(".")
print("extracted", len(names))

subprocess.run(["git", "config", "user.email", "office@tashtawy.github.io"], check=True)
subprocess.run(["git", "config", "user.name", "tashtawy"], check=True)
subprocess.run(["git", "add", "-A"], check=True)
subprocess.run(["git", "commit", "-m", "Fix category counts and add medical batch (20 pages, 7 categories)"], check=True)
subprocess.run(["git", "push"], check=True)

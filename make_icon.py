import base64
import glob
import io
import os
import sys

from PIL import Image

here = os.path.dirname(os.path.abspath(__file__))
src = sys.argv[1] if len(sys.argv) > 1 else None
if not src:
    found = glob.glob(os.path.join(here, "*.ico*")) + glob.glob(os.path.join(here, "*.png"))
    found = [f for f in found if not f.endswith(".py")]
    if not found:
        sys.exit("Положи icon.ico (или png) рядом с make_icon.py")
    src = found[0]

buf = io.BytesIO()
Image.open(src).convert("RGBA").save(
    buf, format="ICO",
    sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
data = buf.getvalue()

with open(os.path.join(here, "icon.ico"), "wb") as f:
    f.write(data)
with open(os.path.join(here, "icon_data.py"), "w", encoding="utf-8") as f:
    f.write("ICON_B64 = (\n")
    b64 = base64.b64encode(data).decode()
    for i in range(0, len(b64), 100):
        f.write(f'    "{b64[i:i + 100]}"\n')
    f.write(")\n")

print("Готово:", src, "-> icon_data.py и icon.ico")

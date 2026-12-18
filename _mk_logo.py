from PIL import Image
import base64, io
img = Image.open('app/static/logo.png').convert('RGBA')
w = 220
h = int(img.size[1]*w/img.size[0])
img = img.resize((w,h), Image.LANCZOS)
buf = io.BytesIO()
img.save(buf, format='PNG', optimize=True)
b64 = base64.b64encode(buf.getvalue()).decode()
open('app/static/logo_small_b64.txt','w').write(b64)
print('b64len', len(b64), 'size', len(buf.getvalue()))

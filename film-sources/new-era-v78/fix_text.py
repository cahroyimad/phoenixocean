"""Replace the clipped 'A new era has begun.' line with a clean redraw.
Usage: python3 fix_text.py original.mp4 delogo_all.mp4 newtext.png out.mp4"""
import subprocess, sys
import numpy as np
from PIL import Image

orig, dlg, png, out = sys.argv[1:5]
W, H, FPS = 1280, 720, 30
BOX = (316, 382, 404, 876)            # y0, y1, x0, x1 of the cleaned area
REF = 1779                            # frame where the old text is gone and the icon is in
SYN = range(1771, REF)                # frames rebuilt during the logo fade-in

txt = np.asarray(Image.open(png).convert("RGBA")).astype(float)
t_rgb, t_a = txt[..., :3], txt[..., 3:] / 255.0

def alpha(t):
    if t < 55.9: return 0.0
    if t < 56.5: return (t - 55.9) / 0.6
    if t < 58.5: return 1.0
    return max(0.0, 1 - (t - 58.5) / 0.74)

def reader(path):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                            stdout=subprocess.PIPE)

def grab(path, n):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"select='eq(n,{n})'", "-vsync", "0",
                          "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(float)

O_ref, D_ref, O_pre = grab(orig, REF), grab(dlg, REF), grab(orig, 1766)
icon_add = O_ref - D_ref                                     # icon + glow inside the box, over background
lum = icon_add.mean(2)
M = np.clip(lum / 60.0, 0, 1)[..., None]                    # where the icon is (hides text under it)
probe = (slice(300, 314), slice(600, 680))                  # icon area above the box, no text there
k_den = (O_ref[probe] - O_pre[probe]).mean()

y0, y1, x0, x1 = BOX
ro, rd = reader(orig), reader(dlg)
enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                        "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                        "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
n = 0
size = W * H * 3
while True:
    bo, bd = ro.stdout.read(size), rd.stdout.read(size)
    if len(bo) < size: break
    t = n / FPS
    if 55.85 <= t and n < REF:
        O = np.frombuffer(bo, np.uint8).reshape(H, W, 3).astype(float)
        D = np.frombuffer(bd, np.uint8).reshape(H, W, 3).astype(float)
        a = t_a * alpha(t)
        f = O.copy()
        reg = D[y0:y1, x0:x1]
        if n in SYN:
            k = float(np.clip((O[probe] - O_pre[probe]).mean() / k_den, 0, 1))
            aa = a[y0:y1, x0:x1] * (1 - k * M[y0:y1, x0:x1])
            reg = reg * (1 - aa) + t_rgb[y0:y1, x0:x1] * aa + k * icon_add[y0:y1, x0:x1]
        else:
            aa = a[y0:y1, x0:x1]
            reg = reg * (1 - aa) + t_rgb[y0:y1, x0:x1] * aa
        f[y0:y1, x0:x1] = reg
        enc.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
    else:
        enc.stdin.write(bo)
    n += 1
enc.stdin.close(); enc.wait()
print("frames", n)

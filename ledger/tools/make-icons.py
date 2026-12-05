"""쿨하우스 작업장부 PWA 아이콘 생성 (네이비 배경 + 흰 눈꽃)."""
import math
from PIL import Image, ImageDraw

NAVY = (18, 54, 92)
NAVY_LIGHT = (27, 74, 120)
WHITE = (255, 255, 255)
SS = 4  # supersample


def make(size: int) -> Image.Image:
    S = size * SS
    img = Image.new("RGB", (S, S), NAVY)
    d = ImageDraw.Draw(img)

    # 은은한 중앙 그라데이션 (깊이감)
    cx = cy = S / 2
    steps = 120
    for i in range(steps, 0, -1):
        t = i / steps
        r = (S * 0.78) * t
        col = tuple(
            int(NAVY_LIGHT[k] + (NAVY[k] - NAVY_LIGHT[k]) * (t ** 0.85))
            for k in range(3)
        )
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)

    # 눈꽃 기하
    arm = S * 0.295          # 팔 길이 (반지름)
    w = max(2, int(S * 0.042))  # 선 두께
    cap = w / 2

    def line(p1, p2, width=w, color=WHITE):
        d.line([p1, p2], fill=color, width=width, joint="curve")
        for p in (p1, p2):
            d.ellipse([p[0] - width / 2, p[1] - width / 2,
                       p[0] + width / 2, p[1] + width / 2], fill=color)

    for i in range(6):
        ang = math.radians(i * 60 - 90)
        tip = (cx + arm * math.cos(ang), cy + arm * math.sin(ang))
        line((cx, cy), tip)

        # 팔 중간의 가지 두 쌍
        for frac, blen, bdeg in ((0.52, 0.115, 42), (0.80, 0.085, 42)):
            bx = cx + arm * frac * math.cos(ang)
            by = cy + arm * frac * math.sin(ang)
            for sgn in (-1, 1):
                ba = ang + math.radians(sgn * bdeg)
                ex = bx + S * blen * math.cos(ba)
                ey = by + S * blen * math.sin(ba)
                line((bx, by), (ex, ey), width=max(2, int(w * 0.72)))

    img = img.resize((size, size), Image.LANCZOS)
    return img


for s in (192, 512):
    out = f"/workspace/coolhouse-repo/ledger/icon-{s}.png"
    make(s).save(out, "PNG", optimize=True)
    print(out)

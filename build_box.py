#!/usr/bin/env python3
"""Isometric gift-box SVG generator -> writes _box.svg and index.html from index.template.html"""
import math

# ---------- geometry (isometric, 2:1) ----------
DX, DY = 80.0, -40.0        # right edge vector (half width, half depth)
BH = 104.0                  # body height
OV = 8.0                    # lid overhang
LH = 26.0                   # lid height
RB = 13.0                   # ribbon half width
CX = 160.0

F = (160.0, 246.0)          # front-bottom corner
R = (F[0] + DX, F[1] + DY)
B = (F[0], F[1] + 2 * DY)
L = (F[0] - DX, F[1] + DY)

F2 = (F[0], F[1] - BH)
R2 = (R[0], R[1] - BH)
B2 = (B[0], B[1] - BH)
L2 = (L[0], L[1] - BH)

n = math.hypot(DX, DY)
uR = (DX / n, DY / n)
uL = (-DX / n, DY / n)

LF = (F2[0], F2[1] + OV)
LR = (R2[0] + OV * uR[0], R2[1] + OV * uR[1])
LB = (B2[0], B2[1] - OV)
LL = (L2[0] + OV * uL[0], L2[1] + OV * uL[1])

LFt = (LF[0], LF[1] - LH)
LRt = (LR[0], LR[1] - LH)
LBt = (LB[0], LB[1] - LH)
LLt = (LL[0], LL[1] - LH)

YBOW = (LFt[1] + LBt[1]) / 2.0          # centre of the lid top rhombus


def pts(*ps):
    return " ".join(f"{round(x,2)},{round(y,2)}" for x, y in ps)


def lerp_y(p1, p2, x):
    t = (x - p1[0]) / (p2[0] - p1[0])
    return p1[1] + t * (p2[1] - p1[1])


def lerp_x(p1, p2, y):
    """x on the segment p1->p2 at given y"""
    t = (y - p1[1]) / (p2[1] - p1[1])
    return p1[0] + t * (p2[0] - p1[0])


def band(p1, p2, half, side):
    """band of ribbon on a face: from corner p1 along edge p1->p2"""
    sl = (p2[1] - p1[1]) / (p2[0] - p1[0])
    dx = half * side
    return [(p1[0], p1[1]), (p1[0] + dx, p1[1] + sl * dx)]


# body ribbon: vertical band down the front corner
body_r = [(F2[0], F2[1]), (F2[0] + RB, F2[1] - RB * 0.5), (F[0] + RB, F[1] - RB * 0.5), (F[0], F[1])]
body_l = [(F2[0], F2[1]), (F2[0] - RB, F2[1] - RB * 0.5), (F[0] - RB, F[1] - RB * 0.5), (F[0], F[1])]

# lid side ribbons
sl_lid = (LRt[1] - LFt[1]) / (LRt[0] - LFt[0])
lid_r = [(LF[0], LF[1]), (LF[0] + RB, LF[1] + sl_lid * RB), (LFt[0] + RB, LFt[1] + sl_lid * RB), (LFt[0], LFt[1])]
lid_l = [(LF[0], LF[1]), (LF[0] - RB, LF[1] + sl_lid * -RB), (LFt[0] - RB, LFt[1] + sl_lid * -RB), (LFt[0], LFt[1])]

# lid-top cross
v1, v2 = CX - RB, CX + RB
v_bot = lerp_y(LFt, LRt, v2)
v_top = lerp_y(LBt, LRt, v2)
h1, h2 = YBOW - RB, YBOW + RB
h_ll = lerp_x(LLt, LFt, h2)     # left, on the front-left edge
h_lh = lerp_x(LLt, LBt, h1)     # left, on the back-left edge
h_rl = lerp_x(LRt, LFt, h2)
h_rh = lerp_x(LRt, LBt, h1)

# ground shadow
SC = (160.0, 252.0)

# bow
BX, BY = CX, YBOW
loop_dx, loop_dy = 33.0, -9.0
rx, ry = 30.0, 14.0

SVG = f'''<svg id="giftSvg" viewBox="0 0 320 320" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">
  <defs>
    <linearGradient id="gLidTop" x1="0.1" y1="0" x2="0.75" y2="1">
      <stop offset="0" stop-color="#ffa8b9"/>
      <stop offset="0.5" stop-color="#ff7794"/>
      <stop offset="1" stop-color="#f0526f"/>
    </linearGradient>
    <linearGradient id="gLidR" x1="0" y1="0" x2="0.25" y2="1">
      <stop offset="0" stop-color="#ff6b86"/>
      <stop offset="0.55" stop-color="#e8314f"/>
      <stop offset="1" stop-color="#c11837"/>
    </linearGradient>
    <linearGradient id="gLidL" x1="1" y1="0" x2="0.15" y2="1">
      <stop offset="0" stop-color="#d92a4c"/>
      <stop offset="1" stop-color="#8c0c26"/>
    </linearGradient>
    <linearGradient id="gBodyR" x1="0" y1="0" x2="0.3" y2="1">
      <stop offset="0" stop-color="#e02a4c"/>
      <stop offset="0.45" stop-color="#bd1136"/>
      <stop offset="1" stop-color="#7c0620"/>
    </linearGradient>
    <linearGradient id="gBodyL" x1="1" y1="0" x2="0.2" y2="1">
      <stop offset="0" stop-color="#a80f2f"/>
      <stop offset="1" stop-color="#56020f"/>
    </linearGradient>
    <linearGradient id="gGoldTop" x1="0" y1="0" x2="1" y2="0.5">
      <stop offset="0" stop-color="#fff2c2"/>
      <stop offset="0.4" stop-color="#ffd75f"/>
      <stop offset="1" stop-color="#e2a022"/>
    </linearGradient>
    <linearGradient id="gGoldR" x1="0" y1="0" x2="1" y2="0.7">
      <stop offset="0" stop-color="#ffdf8f"/>
      <stop offset="0.5" stop-color="#f5b73d"/>
      <stop offset="1" stop-color="#b87510"/>
    </linearGradient>
    <linearGradient id="gGoldL" x1="0" y1="0" x2="1" y2="0.7">
      <stop offset="0" stop-color="#e8ad3d"/>
      <stop offset="1" stop-color="#8d5706"/>
    </linearGradient>
    <radialGradient id="gCavity" cx="0.5" cy="0.55" r="0.6">
      <stop offset="0" stop-color="#fff0bd"/>
      <stop offset="0.35" stop-color="#ff9a3d"/>
      <stop offset="0.75" stop-color="#8a0a1f"/>
      <stop offset="1" stop-color="#2c0209"/>
    </radialGradient>
    <radialGradient id="gBow" cx="0.32" cy="0.25" r="0.9">
      <stop offset="0" stop-color="#fff6cf"/>
      <stop offset="0.45" stop-color="#ffd45c"/>
      <stop offset="1" stop-color="#d1900f"/>
    </radialGradient>
    <radialGradient id="gShadow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#000000" stop-opacity="0.82"/>
      <stop offset="0.55" stop-color="#000000" stop-opacity="0.42"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="gHot" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#fff3c0" stop-opacity="0.95"/>
      <stop offset="0.6" stop-color="#ff9a2e" stop-opacity="0.35"/>
      <stop offset="1" stop-color="#ff6a00" stop-opacity="0"/>
    </radialGradient>
    <filter id="softGlow" x="-70%" y="-70%" width="240%" height="240%">
      <feGaussianBlur stdDeviation="6"/>
    </filter>
  </defs>

  <g id="boxRoot" transform="translate(0,24)">
    <!-- ground shadow -->
    <ellipse cx="{SC[0]}" cy="{SC[1]}" rx="132" ry="30" fill="url(#gShadow)"/>

    <!-- ============ BODY ============ -->
    <g id="bodyGRP">
      <polygon points="{pts(F, R, R2, F2)}" fill="url(#gBodyR)"/>
      <polygon points="{pts(F, L, L2, F2)}" fill="url(#gBodyL)"/>
      <polygon points="{pts(F2, R2, B2, L2)}" fill="url(#gCavity)"/>
      <polygon points="{pts(*body_r)}" fill="url(#gGoldR)"/>
      <polygon points="{pts(*body_l)}" fill="url(#gGoldL)"/>
      <polyline points="{pts(F2, F)}" fill="none" stroke="#ff9fb0" stroke-opacity="0.30" stroke-width="1"/>
      <polyline points="{pts(R, F)}" fill="none" stroke="#ff8fa2" stroke-opacity="0.22" stroke-width="1"/>
    </g>

    <!-- light escaping through the seam -->
    <g id="seamGRP" opacity="0">
      <polygon points="{pts(LF, LL, LLt, LFt)}" fill="url(#gHot)" opacity="0.85"/>
      <polygon points="{pts(LF, LR, LRt, LFt)}" fill="url(#gHot)" opacity="0.5"/>
      <polyline points="{pts(LL, LF, LR)}" fill="none" stroke="#fff4cc" stroke-width="5" stroke-linejoin="round" filter="url(#softGlow)"/>
      <polyline points="{pts(LL, LF, LR)}" fill="none" stroke="#fffdf2" stroke-width="2" stroke-linejoin="round"/>
    </g>

    <!-- ============ LID ============ -->
    <g id="lidGRP">
      <polygon points="{pts(LF, LR, LRt, LFt)}" fill="url(#gLidR)"/>
      <polygon points="{pts(LF, LL, LLt, LFt)}" fill="url(#gLidL)"/>
      <polygon points="{pts(LFt, LRt, LBt, LLt)}" fill="url(#gLidTop)"/>

      <!-- ribbons wrapping the lid -->
      <polygon points="{pts((v1, v_bot), (v2, v_bot), (v2, v_top), (v1, v_top))}" fill="url(#gGoldTop)"/>
      <polygon points="{pts((h_ll, h2), (h_rl, h2), (h_rh, h1), (h_lh, h1))}" fill="url(#gGoldTop)" opacity="0.92"/>
      <polygon points="{pts(*lid_r)}" fill="url(#gGoldR)"/>
      <polygon points="{pts(*lid_l)}" fill="url(#gGoldL)"/>

      <!-- rim + shadow under the lid -->
      <polyline points="{pts(LLt, LFt, LRt)}" fill="none" stroke="#ffc2cf" stroke-opacity="0.45" stroke-width="1.1"/>
      <polyline points="{pts(LL, LF, LR)}" fill="none" stroke="#4d0110" stroke-opacity="0.55" stroke-width="2.6" stroke-linejoin="round"/>
      <polyline points="{pts(LBt, LRt)}" fill="none" stroke="#ffffff" stroke-opacity="0.28" stroke-width="1"/>
      <polyline points="{pts(LBt, LLt)}" fill="none" stroke="#ffffff" stroke-opacity="0.14" stroke-width="1"/>

      <!-- bow -->
      <g id="bowGRP">
        <ellipse cx="{BX - loop_dx}" cy="{BY + loop_dy + 3}" rx="{rx*1.02}" ry="{ry*1.05}"
                 transform="rotate(-15 {BX - loop_dx} {BY + loop_dy + 3})" fill="#6e0a18" opacity="0.42"/>
        <ellipse cx="{BX + loop_dx}" cy="{BY + loop_dy + 3}" rx="{rx*1.02}" ry="{ry*1.05}"
                 transform="rotate(15 {BX + loop_dx} {BY + loop_dy + 3})" fill="#6e0a18" opacity="0.38"/>
        <ellipse cx="{BX - loop_dx}" cy="{BY + loop_dy}" rx="{rx}" ry="{ry}"
                 transform="rotate(-22 {BX - loop_dx} {BY + loop_dy})" fill="url(#gBow)" stroke="#b17a10" stroke-opacity="0.35" stroke-width="0.8"/>
        <ellipse cx="{BX + loop_dx}" cy="{BY + loop_dy}" rx="{rx}" ry="{ry}"
                 transform="rotate(22 {BX + loop_dx} {BY + loop_dy})" fill="url(#gBow)" stroke="#b17a10" stroke-opacity="0.3" stroke-width="0.8"/>
        <ellipse cx="{BX - loop_dx + 9}" cy="{BY + loop_dy + 2}" rx="{rx*0.45}" ry="{ry*0.55}"
                 transform="rotate(-22 {BX - loop_dx + 9} {BY + loop_dy + 2})" fill="#a86c08" opacity="0.28"/>
        <ellipse cx="{BX + loop_dx - 9}" cy="{BY + loop_dy + 2}" rx="{rx*0.45}" ry="{ry*0.55}"
                 transform="rotate(22 {BX + loop_dx - 9} {BY + loop_dy + 2})" fill="#a86c08" opacity="0.24"/>
        <path d="M{BX - 42},{BY + 2} q 12,-9 24,-4" fill="none" stroke="#fffbe8" stroke-opacity="0.55" stroke-width="2" stroke-linecap="round" transform="rotate(-22 {BX} {BY})"/>
        <path d="M{BX + 18},{BY - 12} q 12,-5 24,4" fill="none" stroke="#fffbe8" stroke-opacity="0.45" stroke-width="2" stroke-linecap="round" transform="rotate(22 {BX} {BY})"/>
        <ellipse cx="{BX}" cy="{BY}" rx="12" ry="11" fill="url(#gBow)" stroke="#a86f0d" stroke-opacity="0.35" stroke-width="1"/>
        <ellipse cx="{BX - 4}" cy="{BY - 4}" rx="4.4" ry="3.4" fill="#fff8dd" opacity="0.6"/>
      </g>
    </g>
  </g>
</svg>
'''

with open("_box.svg", "w", encoding="utf-8") as f:
    f.write(SVG)

with open("index.template.html", encoding="utf-8") as f:
    tpl = f.read()
with open("index.html", "w", encoding="utf-8") as f:
    f.write(tpl.replace("<!--GIFT_SVG-->", SVG.strip()))

print("ok", len(SVG))

#!/usr/bin/env python3
"""Isometric gift-box SVG generator -> writes _box.svg and index.html from index.template.html"""
import math

# ---------- geometry (isometric, 2:1) ----------
CX = 160.0
F = (160.0, 238.0)          # front-bottom corner
DX, DY = 82.0, -41.0        # right edge vector
BH = 96.0                   # body height
OV = 7.0                    # lid overhang
LH = 30.0                   # lid height
RB = 12.0                   # ribbon half width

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


def pts(*ps):
    return " ".join(f"{round(x,2)},{round(y,2)}" for x, y in ps)


def lerp_y(p1, p2, x):
    """y on the segment p1->p2 at given x"""
    t = (x - p1[0]) / (p2[0] - p1[0])
    return p1[1] + t * (p2[1] - p1[1])


# lid ribbon cross on the lid top (rhombus LFt -> LRt -> LBt -> LLt)
vx1, vx2 = CX - RB, CX + RB
v_top = lerp_y(LBt, LRt, vx2)
v_bot = lerp_y(LFt, LRt, vx2)
hy1, hy2 = 71 - RB, 71 + RB  # horizontal band edges (through rhombus centre y)
h_left_low = lerp_y(LLt, LFt, hy2)
h_left_high = lerp_y(LLt, LBt, hy1)
h_right_low = lerp_y(LRt, LFt, hy2)
h_right_high = lerp_y(LRt, LBt, hy1)

BOW = (CX, 71.0)

SVG = f'''<svg id="giftSvg" viewBox="0 0 320 300" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">
  <defs>
    <linearGradient id="gLidTop" x1="0" y1="0" x2="0.6" y2="1">
      <stop offset="0" stop-color="#ff92a6"/>
      <stop offset="0.55" stop-color="#ff6b86"/>
      <stop offset="1" stop-color="#f0466b"/>
    </linearGradient>
    <linearGradient id="gLidR" x1="0" y1="0" x2="0.2" y2="1">
      <stop offset="0" stop-color="#ff5674"/>
      <stop offset="1" stop-color="#c2173b"/>
    </linearGradient>
    <linearGradient id="gLidL" x1="1" y1="0" x2="0.2" y2="1">
      <stop offset="0" stop-color="#d92a4e"/>
      <stop offset="1" stop-color="#8e0c28"/>
    </linearGradient>
    <linearGradient id="gBodyR" x1="0" y1="0" x2="0.25" y2="1">
      <stop offset="0" stop-color="#e8365c"/>
      <stop offset="0.5" stop-color="#c8173c"/>
      <stop offset="1" stop-color="#8d0722"/>
    </linearGradient>
    <linearGradient id="gBodyL" x1="1" y1="0" x2="0.3" y2="1">
      <stop offset="0" stop-color="#b31134"/>
      <stop offset="1" stop-color="#630315"/>
    </linearGradient>
    <linearGradient id="gGoldTop" x1="0" y1="0" x2="1" y2="0.4">
      <stop offset="0" stop-color="#ffeaa7"/>
      <stop offset="0.45" stop-color="#ffd15c"/>
      <stop offset="1" stop-color="#e6a127"/>
    </linearGradient>
    <linearGradient id="gGoldSide" x1="0" y1="0" x2="1" y2="0.6">
      <stop offset="0" stop-color="#ffd881"/>
      <stop offset="0.5" stop-color="#f3b33c"/>
      <stop offset="1" stop-color="#b97a12"/>
    </linearGradient>
    <linearGradient id="gGoldDark" x1="0" y1="0" x2="1" y2="0.6">
      <stop offset="0" stop-color="#eab347"/>
      <stop offset="1" stop-color="#96600a"/>
    </linearGradient>
    <radialGradient id="gCavity" cx="0.5" cy="0.5" r="0.55">
      <stop offset="0" stop-color="#ffe9b0" stop-opacity="0.95"/>
      <stop offset="0.45" stop-color="#ff8a3c" stop-opacity="0.55"/>
      <stop offset="1" stop-color="#4a0413" stop-opacity="1"/>
    </radialGradient>
    <radialGradient id="gBow" cx="0.35" cy="0.3" r="0.8">
      <stop offset="0" stop-color="#fff3c4"/>
      <stop offset="0.5" stop-color="#ffd35f"/>
      <stop offset="1" stop-color="#d99a1c"/>
    </radialGradient>
    <filter id="softGlow" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="5" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>

  <g id="boxRoot" transform="translate(0,22)">
    <!-- ground shadow -->
    <ellipse cx="160" cy="252" rx="118" ry="26" fill="#000" opacity="0.55" filter="url(#softGlow)"/>

    <!-- ============ BODY ============ -->
    <g id="bodyGRP">
      <polygon points="{pts(F, R, R2, F2)}" fill="url(#gBodyR)"/>
      <polygon points="{pts(F, L, L2, F2)}" fill="url(#gBodyL)"/>
      <!-- open cavity (revealed when the lid lifts) -->
      <polygon points="{pts(F2, R2, B2, L2)}" fill="url(#gCavity)" opacity="0.95"/>
      <!-- ribbon down the front corner -->
      <polygon points="{pts(R2, (R2[0]+RB, R2[1]-RB*0.5), (F[0]+RB, F[1]-RB*0.5), F)}" fill="url(#gGoldSide)"/>
      <polygon points="{pts(L2, (L2[0]-RB, L2[1]-RB*0.5), (F[0]-RB, F[1]-RB*0.5), F)}" fill="url(#gGoldDark)"/>
      <!-- edge highlights -->
      <polyline points="{pts(F2, F)}" fill="none" stroke="#ff9fb0" stroke-opacity="0.45" stroke-width="1.2"/>
      <polyline points="{pts(R, F)}" fill="none" stroke="#ff8fa2" stroke-opacity="0.35" stroke-width="1.2"/>
      <!-- seam light -->
      <g id="seamGRP" opacity="0">
        <polyline points="{pts(LF, F2)}" fill="none" stroke="#fff6d0" stroke-width="4" filter="url(#softGlow)"/>
        <polyline points="{pts(LF, LF)}" fill="none" stroke="#fff6d0" stroke-width="4" filter="url(#softGlow)"/>
        <polyline points="{pts(F2, R2)}" fill="none" stroke="#fff6d0" stroke-width="4" filter="url(#softGlow)"/>
        <polyline points="{pts(F2, L2)}" fill="none" stroke="#fff6d0" stroke-width="4" filter="url(#softGlow)"/>
      </g>
    </g>

    <!-- ============ LID ============ -->
    <g id="lidGRP">
      <!-- lid sides -->
      <polygon points="{pts(LF, LR, LRt, LFt)}" fill="url(#gLidR)"/>
      <polygon points="{pts(LF, LL, LLt, LFt)}" fill="url(#gLidL)"/>
      <!-- lid top -->
      <polygon points="{pts(LFt, LRt, LBt, LLt)}" fill="url(#gLidTop)"/>
      <!-- ribbons on lid top -->
      <polygon points="{pts((vx1, v_bot), (vx2, v_bot), (vx2, v_top), (vx1, v_top))}" fill="url(#gGoldTop)"/>
      <polygon points="{pts((h_left_low, hy2), (h_right_low, hy2), (h_right_high, hy1), (h_left_high, hy1))}" fill="url(#gGoldTop)" opacity="0.95"/>
      <!-- ribbons on lid sides -->
      <polygon points="{pts(LF, (LF[0]+RB, LF[1]-RB*0.5), (LFt[0]+RB, LFt[1]-RB*0.5), LFt)}" fill="url(#gGoldSide)"/>
      <polygon points="{pts(LF, (LF[0]-RB, LF[1]-RB*0.5), (LFt[0]-RB, LFt[1]-RB*0.5), LFt)}" fill="url(#gGoldDark)"/>
      <!-- lid rim highlight -->
      <polyline points="{pts(LLt, LFt, LRt)}" fill="none" stroke="#ffb3c2" stroke-opacity="0.55" stroke-width="1.4"/>
      <polyline points="{pts(LBt, LRt)}" fill="none" stroke="#ffffff" stroke-opacity="0.30" stroke-width="1.2"/>
      <polyline points="{pts(LBt, LLt)}" fill="none" stroke="#ffffff" stroke-opacity="0.16" stroke-width="1.2"/>
      <!-- bow -->
      <g id="bowGRP">
        <path d="M{BOW[0]},{BOW[1]} C{BOW[0]-20},{BOW[1]-24} {BOW[0]-52},{BOW[1]-22} {BOW[0]-50},{BOW[1]-2}
                 C{BOW[0]-48},{BOW[1]+16} {BOW[0]-22},{BOW[1]+14} {BOW[0]},{BOW[1]} Z" fill="url(#gBow)"/>
        <path d="M{BOW[0]},{BOW[1]} C{BOW[0]+20},{BOW[1]-24} {BOW[0]+52},{BOW[1]-22} {BOW[0]+50},{BOW[1]-2}
                 C{BOW[0]+48},{BOW[1]+16} {BOW[0]+22},{BOW[1]+14} {BOW[0]},{BOW[1]} Z" fill="url(#gBow)"/>
        <path d="M{BOW[0]-50},{BOW[1]-2} C{BOW[0]-34},{BOW[1]-8} {BOW[0]-24},{BOW[1]-2} {BOW[0]-14},{BOW[1]+2}"
              fill="none" stroke="#a56c0d" stroke-opacity="0.45" stroke-width="1.6"/>
        <path d="M{BOW[0]+50},{BOW[1]-2} C{BOW[0]+34},{BOW[1]-8} {BOW[0]+24},{BOW[1]-2} {BOW[0]+14},{BOW[1]+2}"
              fill="none" stroke="#a56c0d" stroke-opacity="0.35" stroke-width="1.6"/>
        <ellipse cx="{BOW[0]}" cy="{BOW[1]}" rx="10" ry="9" fill="url(#gBow)" stroke="#b47c11" stroke-opacity="0.35" stroke-width="1"/>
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

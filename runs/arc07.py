# arc07 - Procedural architectural reconstruction from arcade.png
# Coordinate system: Z up, ground = 0, main wall block 18 x 10 m centered at X=Y=0, front faces -Y.

W = 18.0
D = 10.0
HX = W * 0.5   # 9.0
HY = D * 0.5   # 5.0

PLINTH_H = 0.60
FLOOR_H = 3.30
EAVES_Z = PLINTH_H + 3.0 * FLOOR_H  # 10.50
RIDGE_Z = 14.30
ROOF_RISE = RIDGE_Z - EAVES_Z       # 3.80
OVERHANG_X = 0.35
OVERHANG_Y = 0.45

ROOF_LEN_HALF = math.sqrt((HY + OVERHANG_Y) ** 2 + (ROOF_RISE * (HY + OVERHANG_Y) / HY) ** 2)
ROOF_SLOPE_RAD = math.atan2(ROOF_RISE, HY)
ROOF_SLOPE_DEG = math.degrees(ROOF_SLOPE_RAD)

# Helper for a window oriented facing -Y (side='front'), +X ('right'), or -X ('left')
def add_window_front(cx, cz, y_wall, w=1.28, h=2.08):
    # Glass pane recessed slightly in front of wall face so it never z-fights
    box(cx, y_wall - 0.04, cz, w - 0.16, 0.06, h - 0.16, "glass")
    # Ivory frame jambs
    ft = 0.11
    box(cx - (w * 0.5 - ft * 0.5), y_wall - 0.08, cz, ft, 0.14, h, "ivory")
    box(cx + (w * 0.5 - ft * 0.5), y_wall - 0.08, cz, ft, 0.14, h, "ivory")
    # Bottom sill (wider and deeper)
    box(cx, y_wall - 0.14, cz - h * 0.5 - 0.08, w + 0.24, 0.26, 0.16, "ivory")
    # Top lintel
    box(cx, y_wall - 0.12, cz + h * 0.5 + 0.09, w + 0.20, 0.20, 0.18, "ivory")
    # Keystone
    box(cx, y_wall - 0.15, cz + h * 0.5 + 0.12, 0.20, 0.22, 0.24, "ivory")
    # Mullions (vertical center + upper horizontal transom)
    box(cx, y_wall - 0.08, cz, 0.07, 0.06, h - 0.18, "ivory")
    box(cx, y_wall - 0.08, cz + h * 0.18, w - 0.18, 0.06, 0.07, "ivory")

def add_window_side(x_wall, cy, cz, sign, w=1.28, h=2.08):
    # sign = +1 for right (+X), -1 for left (-X)
    box(x_wall + sign * 0.04, cy, cz, 0.06, w - 0.16, h - 0.16, "glass")
    ft = 0.11
    box(x_wall + sign * 0.08, cy - (w * 0.5 - ft * 0.5), cz, 0.14, ft, h, "ivory")
    box(x_wall + sign * 0.08, cy + (w * 0.5 - ft * 0.5), cz, 0.14, ft, h, "ivory")
    box(x_wall + sign * 0.14, cy, cz - h * 0.5 - 0.08, 0.26, w + 0.24, 0.16, "ivory")
    box(x_wall + sign * 0.12, cy, cz + h * 0.5 + 0.09, 0.20, w + 0.20, 0.18, "ivory")
    box(x_wall + sign * 0.15, cy, cz + h * 0.5 + 0.12, 0.22, 0.20, 0.24, "ivory")
    box(x_wall + sign * 0.08, cy, cz, 0.06, 0.07, h - 0.18, "ivory")
    box(x_wall + sign * 0.08, cy, cz + h * 0.18, 0.06, w - 0.18, 0.07, "ivory")

def add_balcony(cx, z_floor, width, depth=0.88):
    y_back = -HY
    y_mid = y_back - depth * 0.5
    y_front = y_back - depth
    # Slab
    box(cx, y_mid, z_floor, width, depth, 0.12, "stone")
    # Support brackets underneath
    n_brk = 3 if width > 3.8 else 2
    for i in range(n_brk):
        t = i / (n_brk - 1) - 0.5 if n_brk > 1 else 0.0
        bx = cx + t * (width - 0.65)
        box(bx, y_back - depth * 0.42, z_floor - 0.30, 0.10, depth * 0.85, 0.10, "iron", rx=-38)
    # Railing
    rail_h = 0.92
    z_bot = z_floor + 0.14
    z_top = z_floor + rail_h
    # Top and bottom rails (front)
    box(cx, y_front + 0.04, z_top, width, 0.06, 0.06, "iron")
    box(cx, y_front + 0.04, z_bot, width, 0.06, 0.05, "iron")
    # Side rails
    for sx in (-1, 1):
        px = cx + sx * (width * 0.5 - 0.04)
        box(px, y_mid, z_top, 0.06, depth, 0.06, "iron")
        box(px, y_mid, z_bot, 0.06, depth, 0.05, "iron")
        # Front corner posts with gold finial
        box(px, y_front + 0.04, z_floor + rail_h * 0.5 + 0.03, 0.08, 0.08, rail_h + 0.06, "iron")
        box(px, y_front + 0.04, z_top + 0.08, 0.12, 0.12, 0.12, "gold")
    # Front balusters
    n_bal = int(round((width - 0.24) / 0.17))
    for i in range(n_bal + 1):
        bx = cx - (width * 0.5 - 0.12) + i * ((width - 0.24) / n_bal)
        box(bx, y_front + 0.04, (z_bot + z_top) * 0.5, 0.035, 0.035, z_top - z_bot, "iron")
    # Side balusters
    n_side = 4
    for sx in (-1, 1):
        px = cx + sx * (width * 0.5 - 0.04)
        for j in range(1, n_side):
            by = y_front + 0.04 + j * (depth / n_side)
            box(px, by, (z_bot + z_top) * 0.5, 0.035, 0.035, z_top - z_bot, "iron")

def add_dormer(cx):
    dw = 1.65
    dh = 1.50
    y_front = -3.35
    z_base = EAVES_Z + (HY - abs(y_front)) * (ROOF_RISE / HY) - 0.15
    z_mid = z_base + dh * 0.5
    # Cheek walls extending back to main roof
    cheek_d = 1.95
    box(cx - dw * 0.5 + 0.07, y_front + cheek_d * 0.5, z_mid + 0.10, 0.14, cheek_d, dh + 0.20, "brick")
    box(cx + dw * 0.5 - 0.07, y_front + cheek_d * 0.5, z_mid + 0.10, 0.14, cheek_d, dh + 0.20, "brick")
    # Front brick wall backing
    box(cx, y_front + 0.08, z_mid, dw, 0.16, dh, "brick")
    # Window
    ww = 1.12
    wh = 1.10
    wz = z_mid - 0.04
    box(cx, y_front - 0.02, wz, ww - 0.12, 0.06, wh - 0.12, "glass")
    box(cx - ww * 0.5 + 0.04, y_front - 0.05, wz, 0.10, 0.12, wh, "ivory")
    box(cx + ww * 0.5 - 0.04, y_front - 0.05, wz, 0.10, 0.12, wh, "ivory")
    box(cx, y_front - 0.08, wz - wh * 0.5 - 0.05, ww + 0.16, 0.18, 0.10, "ivory")
    box(cx, y_front - 0.05, wz + wh * 0.5 + 0.04, ww + 0.10, 0.12, 0.10, "ivory")
    # Cross mullions
    box(cx, y_front - 0.05, wz, 0.06, 0.06, wh - 0.12, "ivory")
    box(cx, y_front - 0.05, wz, ww - 0.12, 0.06, 0.06, "ivory")
    # Front triangular gable pediment (stepped ivory/brick)
    ped_h = 0.62
    n_steps = 8
    for i in range(n_steps):
        t = i / (n_steps - 1)
        sw = dw * (1.0 - t * 0.92)
        sz = z_base + dh + (i + 0.5) * (ped_h / n_steps)
        box(cx, y_front + 0.05, sz, sw, 0.16, ped_h / n_steps + 0.01, "ivory")
    # Pitched copper roof slopes
    roof_d = 2.45
    roof_y = y_front - 0.12 + roof_d * 0.5
    slope_w = math.sqrt((dw * 0.5 + 0.18) ** 2 + ped_h ** 2)
    ang = math.degrees(math.atan2(ped_h, dw * 0.5 + 0.18))
    box(cx - (dw * 0.25 + 0.08), roof_y, z_base + dh + ped_h * 0.5, slope_w, roof_d, 0.10, "copper", ry=-ang)
    box(cx + (dw * 0.25 + 0.08), roof_y, z_base + dh + ped_h * 0.5, slope_w, roof_d, 0.10, "copper", ry=ang)
    # Ridge cap
    box(cx, roof_y, z_base + dh + ped_h + 0.05, 0.14, roof_d, 0.10, "copper")
    # Front ivory rake trim
    box(cx - (dw * 0.25 + 0.08), y_front - 0.12, z_base + dh + ped_h * 0.5 - 0.03, slope_w, 0.12, 0.12, "ivory", ry=-ang)
    box(cx + (dw * 0.25 + 0.08), y_front - 0.12, z_base + dh + ped_h * 0.5 - 0.03, slope_w, 0.12, 0.12, "ivory", ry=ang)

def add_chimney(cx, cy=0.75):
    z_top = RIDGE_Z + 1.45
    z_bot = EAVES_Z + 1.80
    h = z_top - z_bot
    # Brick stack
    box(cx, cy, z_bot + h * 0.5, 1.05, 0.90, h, "brick")
    # Flared ivory collar
    box(cx, cy, z_top + 0.08, 1.24, 1.08, 0.16, "ivory")
    # Dark slate cap slab
    box(cx, cy, z_top + 0.24, 1.36, 1.20, 0.16, "slate")
    # Two dark iron chimney pots
    for sx in (-0.28, 0.28):
        box(cx + sx, cy, z_top + 0.56, 0.30, 0.30, 0.50, "iron")
        box(cx + sx, cy, z_top + 0.82, 0.36, 0.36, 0.08, "slate")

# -------------------------------------------------------------------------
# 1. Main structure: stone plinth, brick wall block, string courses, cornice
# -------------------------------------------------------------------------
box(0, 0, PLINTH_H * 0.5, W + 0.16, D + 0.16, PLINTH_H, "stone")
box(0, 0, PLINTH_H + (EAVES_Z - PLINTH_H) * 0.5, W, D, EAVES_Z - PLINTH_H, "brick")

# Horizontal ivory belt courses between floors
for zc in (PLINTH_H + FLOOR_H, PLINTH_H + 2.0 * FLOOR_H):
    box(0, 0, zc, W + 0.22, D + 0.22, 0.22, "ivory")

# Eaves cornice (two-tiered ivory)
box(0, 0, EAVES_Z - 0.16, W + 0.34, D + 0.34, 0.16, "ivory")
box(0, 0, EAVES_Z + 0.04, W + 0.52, D + 0.52, 0.22, "ivory")

# -------------------------------------------------------------------------
# 2. Corner quoins (all 4 corners, alternating long/short ivory blocks)
# -------------------------------------------------------------------------
n_quoins = 15
q_step = (EAVES_Z - 0.16 - PLINTH_H) / n_quoins
q_h = q_step * 0.78
for i in range(n_quoins):
    qz = PLINTH_H + (i + 0.5) * q_step
    lx = 0.68 if (i % 2 == 0) else 0.42
    ly = 0.42 if (i % 2 == 0) else 0.68
    for sx in (-1, 1):
        for sy in (-1, 1):
            box(sx * (HX - lx * 0.5 + 0.07), sy * (HY - ly * 0.5 + 0.07), qz, lx + 0.14, ly + 0.14, q_h, "ivory")

# -------------------------------------------------------------------------
# 3. Gable triangles on left and right ends (+X, -X)
# -------------------------------------------------------------------------
n_g = 24
for i in range(n_g):
    t = (i + 0.5) / n_g
    gz = EAVES_Z + t * ROOF_RISE
    gw = D * (1.0 - t)
    if gw > 0.12:
        box(0, 0, gz, W, gw, ROOF_RISE / n_g + 0.02, "brick")

# Diamond attic windows on both gable ends
for sign in (-1, 1):
    gx = sign * HX
    gz = EAVES_Z + 1.55
    ds = 0.96
    box(gx + sign * 0.04, 0, gz, 0.06, ds - 0.14, ds - 0.14, "glass", rx=45)
    # Ivory diamond frame bars
    ft = 0.10
    for s1 in (-1, 1):
        box(gx + sign * 0.08, s1 * (ds * 0.32), gz + ds * 0.32, 0.14, ds, ft, "ivory", rx=s1 * -45)
        box(gx + sign * 0.08, s1 * (ds * 0.32), gz - ds * 0.32, 0.14, ds, ft, "ivory", rx=s1 * 45)
    # Cross mullions inside diamond
    box(gx + sign * 0.08, 0, gz, 0.08, 0.06, ds * 1.15, "ivory")
    box(gx + sign * 0.08, 0, gz, 0.08, ds * 1.15, 0.06, "ivory")

# -------------------------------------------------------------------------
# 4. Pitched slate roof, standing-seam ribs, copper ridge/gutters, rake trim
# -------------------------------------------------------------------------
roof_w = W + 2.0 * OVERHANG_X
half_span = HY + OVERHANG_Y
slope_len = math.sqrt(half_span ** 2 + (ROOF_RISE * half_span / HY) ** 2)
z_roof_mid = EAVES_Z + ROOF_RISE * 0.5 - (OVERHANG_Y * ROOF_RISE / HY) * 0.5 + 0.12
y_roof_mid = half_span * 0.5

# Main roof panels
box(0, -y_roof_mid, z_roof_mid, roof_w, slope_len, 0.18, "slate", rx=ROOF_SLOPE_DEG)
box(0, y_roof_mid, z_roof_mid, roof_w, slope_len, 0.18, "slate", rx=-ROOF_SLOPE_DEG)

# Standing seam ribs
n_ribs = 23
for i in range(n_ribs):
    rx_pos = -HX + 0.2 + i * ((W - 0.4) / (n_ribs - 1))
    box(rx_pos, -y_roof_mid, z_roof_mid + 0.10, 0.06, slope_len - 0.06, 0.06, "iron", rx=ROOF_SLOPE_DEG)
    box(rx_pos, y_roof_mid, z_roof_mid + 0.10, 0.06, slope_len - 0.06, 0.06, "iron", rx=-ROOF_SLOPE_DEG)

# Copper ridge cap
box(0, 0, RIDGE_Z + 0.16, roof_w + 0.04, 0.30, 0.18, "copper")

# Ivory gable rake trim boards
for sx in (-1, 1):
    tx = sx * (HX + OVERHANG_X - 0.08)
    box(tx, -y_roof_mid, z_roof_mid - 0.04, 0.16, slope_len + 0.10, 0.24, "ivory", rx=ROOF_SLOPE_DEG)
    box(tx, y_roof_mid, z_roof_mid - 0.04, 0.16, slope_len + 0.10, 0.24, "ivory", rx=-ROOF_SLOPE_DEG)

# Copper eaves gutters & vertical corner downpipes
z_gutter = EAVES_Z + 0.08
box(0, -(HY + OVERHANG_Y + 0.04), z_gutter, roof_w, 0.16, 0.16, "copper")
box(0, (HY + OVERHANG_Y + 0.04), z_gutter, roof_w, 0.16, 0.16, "copper")
for sx in (-1, 1):
    px = sx * (HX - 0.62)
    box(px, -HY - 0.16, PLINTH_H + (EAVES_Z - PLINTH_H) * 0.5, 0.14, 0.14, EAVES_Z - PLINTH_H, "copper")
    box(px, HY + 0.16, PLINTH_H + (EAVES_Z - PLINTH_H) * 0.5, 0.14, 0.14, EAVES_Z - PLINTH_H, "copper")

# -------------------------------------------------------------------------
# 5. Dormers & chimneys
# -------------------------------------------------------------------------
for dx in (-4.8, 0.0, 4.8):
    add_dormer(dx)

add_chimney(-5.6, 0.75)
add_chimney(5.6, 0.75)

# -------------------------------------------------------------------------
# 6. Front facade windows (7 bays x 3 floors, center ground = entrance door)
# -------------------------------------------------------------------------
front_bays = [-7.2, -4.8, -2.4, 0.0, 2.4, 4.8, 7.2]
floor_win_z = [
    PLINTH_H + FLOOR_H * 0.50,
    PLINTH_H + FLOOR_H * 1.50,
    PLINTH_H + FLOOR_H * 2.50,
]

for fl, fz in enumerate(floor_win_z):
    for bx in front_bays:
        if fl == 0 and bx == 0.0:
            continue
        add_window_front(bx, fz, -HY)

# -------------------------------------------------------------------------
# 7. Side windows (3 bays x 3 floors, left mirrors right)
# -------------------------------------------------------------------------
side_bays = [-2.85, 0.0, 2.85]
for sign in (-1, 1):
    for fz in floor_win_z:
        for by in side_bays:
            add_window_side(sign * HX, by, fz, sign)

# -------------------------------------------------------------------------
# 8. Entrance door, stone steps, red/ivory striped awning, lanterns
# -------------------------------------------------------------------------
# Stone steps leading from ground (z=0) to threshold (z=0.60)
n_steps = 4
for i in range(n_steps):
    sh = (i + 1) * (PLINTH_H / n_steps)
    sd = 1.45 - i * 0.28
    box(0, -HY - sd * 0.5, sh * 0.5, 2.75, sd, sh, "stone")

# Door surround & transom
box(0, -HY - 0.08, PLINTH_H + 1.18, 1.72, 0.16, 2.36, "ivory")
box(-0.62, -HY - 0.05, PLINTH_H + 0.90, 0.56, 0.08, 1.78, "wood")
box(0.62, -HY - 0.05, PLINTH_H + 0.90, 0.56, 0.08, 1.78, "wood")
# Double door panels / divider
box(0, -HY - 0.09, PLINTH_H + 0.90, 0.06, 0.10, 1.80, "ivory")
# Transom glass above doors
box(0, -HY - 0.04, PLINTH_H + 2.02, 1.42, 0.06, 0.42, "glass")
box(0, -HY - 0.08, PLINTH_H + 1.80, 1.50, 0.12, 0.08, "ivory")
# Gold handles
box(-0.14, -HY - 0.13, PLINTH_H + 0.92, 0.06, 0.06, 0.18, "gold")
box(0.14, -HY - 0.13, PLINTH_H + 0.92, 0.06, 0.06, 0.18, "gold")

# Striped awning (red & ivory alternating ribs)
awn_w = 2.65
awn_d = 1.15
n_stripes = 11
sw = awn_w / n_stripes
awn_z = PLINTH_H + 2.75
for i in range(n_stripes):
    sx = -awn_w * 0.5 + (i + 0.5) * sw
    mat = "red" if (i % 2 == 0) else "ivory"
    box(sx, -HY - awn_d * 0.5, awn_z, sw, awn_d, 0.08, mat, rx=-26)
    # Front vertical valance lip
    box(sx, -HY - awn_d + 0.06, awn_z - 0.32, sw, 0.06, 0.16, mat)

# Two wall lanterns flanking the door
for sx in (-1.22, 1.22):
    lz = PLINTH_H + 1.82
    box(sx, -HY - 0.16, lz + 0.16, 0.06, 0.30, 0.06, "iron")
    box(sx, -HY - 0.28, lz, 0.20, 0.20, 0.26, "gold")
    box(sx, -HY - 0.28, lz + 0.16, 0.26, 0.26, 0.08, "iron")
    box(sx, -HY - 0.28, lz - 0.16, 0.14, 0.14, 0.06, "iron")

# -------------------------------------------------------------------------
# 9. Balconies (2 on 2nd floor outer pairs, 1 on 3rd floor center)
# -------------------------------------------------------------------------
add_balcony(-6.0, PLINTH_H + FLOOR_H + 0.06, 3.95)
add_balcony(6.0, PLINTH_H + FLOOR_H + 0.06, 3.95)
add_balcony(0.0, PLINTH_H + 2.0 * FLOOR_H + 0.06, 3.85)

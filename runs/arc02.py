# Procedural 3D reconstruction of arcade.png (arc02)
# Only uses box(x,y,z,w,d,h,m,rx=0,ry=0,rz=0), math, and allowed builtins.

W = 18.0
D = 10.0
HW = W * 0.5  # 9.0
HD = D * 0.5  # 5.0

Z_PLINTH = 0.7
FLOOR_H = 3.4
Z_F1 = Z_PLINTH
Z_F2 = Z_F1 + FLOOR_H  # 4.1
Z_F3 = Z_F2 + FLOOR_H  # 7.5
Z_EAVE = Z_F3 + FLOOR_H  # 10.9
Z_RIDGE = 14.8

ROOF_RISE = Z_RIDGE - Z_EAVE  # 3.9
ROOF_SLOPE_LEN = math.sqrt(HD * HD + ROOF_RISE * ROOF_RISE)
ROOF_PITCH = math.degrees(math.atan2(ROOF_RISE, HD))


def wall_window_front(cx, z_bot, y_face=-HD, win_w=1.32, win_h=2.02):
    """Detailed front window with ivory surround, sill, corbels, lintel, mullions, glass."""
    zc = z_bot + win_h * 0.5
    # Recessed glass pane
    box(cx, y_face - 0.02, zc, win_w - 0.16, 0.04, win_h - 0.16, "glass")
    # Outer ivory frame (jambs)
    frame_t = 0.13
    box(cx - win_w * 0.5, y_face - 0.06, zc, frame_t, 0.14, win_h, "ivory")
    box(cx + win_w * 0.5, y_face - 0.06, zc, frame_t, 0.14, win_h, "ivory")
    # Top lintel (slightly wider and deeper)
    box(cx, y_face - 0.09, z_bot + win_h + 0.09, win_w + 0.28, 0.19, 0.20, "ivory")
    # Keystone on lintel
    box(cx, y_face - 0.13, z_bot + win_h + 0.11, 0.22, 0.12, 0.24, "ivory")
    # Projecting sill
    box(cx, y_face - 0.13, z_bot - 0.07, win_w + 0.30, 0.26, 0.14, "ivory")
    # Two small sill corbels/brackets
    for sx in (-1, 1):
        box(cx + sx * (win_w * 0.36), y_face - 0.10, z_bot - 0.20, 0.14, 0.18, 0.16, "ivory")
    # Inner mullions (2x2)
    box(cx, y_face - 0.05, zc, 0.06, 0.06, win_h - 0.12, "ivory")
    box(cx, y_face - 0.05, z_bot + win_h * 0.56, win_w - 0.12, 0.06, 0.06, "ivory")


def wall_window_side(cy, z_bot, x_sign=1, win_w=1.32, win_h=2.02):
    """Detailed side window on +X (x_sign=1) or -X (x_sign=-1)."""
    x_face = x_sign * HW
    zc = z_bot + win_h * 0.5
    # Glass
    box(x_face + x_sign * 0.02, cy, zc, 0.04, win_w - 0.16, win_h - 0.16, "glass")
    # Jambs
    frame_t = 0.13
    box(x_face + x_sign * 0.06, cy - win_w * 0.5, zc, 0.14, frame_t, win_h, "ivory")
    box(x_face + x_sign * 0.06, cy + win_w * 0.5, zc, 0.14, frame_t, win_h, "ivory")
    # Lintel
    box(x_face + x_sign * 0.09, cy, z_bot + win_h + 0.09, 0.19, win_w + 0.28, 0.20, "ivory")
    # Keystone
    box(x_face + x_sign * 0.13, cy, z_bot + win_h + 0.11, 0.12, 0.22, 0.24, "ivory")
    # Sill
    box(x_face + x_sign * 0.13, cy, z_bot - 0.07, 0.26, win_w + 0.30, 0.14, "ivory")
    # Corbels
    for sy in (-1, 1):
        box(x_face + x_sign * 0.10, cy + sy * (win_w * 0.36), z_bot - 0.20, 0.18, 0.14, 0.16, "ivory")
    # Mullions (2x2)
    box(x_face + x_sign * 0.05, cy, zc, 0.06, 0.06, win_h - 0.12, "ivory")
    box(x_face + x_sign * 0.05, cy, z_bot + win_h * 0.56, 0.06, win_w - 0.12, 0.06, "ivory")


def build_quoins():
    """Alternating long/short ivory corner quoins on all 4 vertical corners."""
    qh = 0.42
    step = 0.52
    z = Z_PLINTH + qh * 0.5 + 0.06
    idx = 0
    while z + qh * 0.5 <= Z_EAVE - 0.05:
        long_x = (idx % 2 == 0)
        wx = 0.62 if long_x else 0.38
        wy = 0.38 if long_x else 0.62
        for sx in (-1, 1):
            for sy in (-1, 1):
                cx = sx * (HW - wx * 0.5 + 0.08)
                cy = sy * (HD - wy * 0.5 + 0.08)
                box(cx, cy, z, wx, wy, qh, "ivory")
        z += step
        idx += 1


def build_balcony(cx, z_deck, width=4.4, depth=0.92):
    """Iron balcony with deck, angled support brackets, railing, balusters, and gold finials."""
    y_face = -HD
    cy = y_face - depth * 0.5
    # Deck slab
    box(cx, cy, z_deck, width, depth, 0.10, "iron")
    # Angled support brackets underneath
    n_br = 3 if width > 3.5 else 2
    for i in range(n_br):
        bx = cx - width * 0.38 + i * (width * 0.76 / max(1, n_br - 1))
        box(bx, y_face - depth * 0.38, z_deck - 0.28, 0.08, depth * 0.78, 0.08, "iron", rx=-32)
    # Railing height
    rh = 0.92
    z_top = z_deck + 0.05 + rh
    z_bot = z_deck + 0.16
    # Front top and bottom rails
    box(cx, y_face - depth + 0.04, z_top, width, 0.06, 0.05, "iron")
    box(cx, y_face - depth + 0.04, z_bot, width, 0.05, 0.04, "iron")
    # Side rails
    for sx in (-1, 1):
        px = cx + sx * (width * 0.5 - 0.03)
        box(px, cy, z_top, 0.06, depth, 0.05, "iron")
        box(px, cy, z_bot, 0.05, depth, 0.04, "iron")
        # Corner post + gold finial
        box(px, y_face - depth + 0.04, z_deck + 0.05 + rh * 0.5, 0.08, 0.08, rh + 0.04, "iron")
        box(px, y_face - depth + 0.04, z_top + 0.07, 0.10, 0.10, 0.10, "gold")
    # Vertical balusters along front
    bal_spacing = 0.17
    n_bal = int((width - 0.24) / bal_spacing)
    if n_bal > 0:
        actual_sp = (width - 0.24) / n_bal
        for i in range(n_bal + 1):
            bx = cx - (width * 0.5 - 0.12) + i * actual_sp
            box(bx, y_face - depth + 0.04, (z_bot + z_top) * 0.5, 0.03, 0.03, z_top - z_bot, "iron")
    # Side balusters
    for sx in (-1, 1):
        px = cx + sx * (width * 0.5 - 0.03)
        for j in range(1, 5):
            by = y_face - j * (depth / 5.0)
            box(px, by, (z_bot + z_top) * 0.5, 0.03, 0.03, z_top - z_bot, "iron")


def build_dormer(cx):
    """Front roof dormer with brick cheeks, ivory frame & pediment, copper roof, 2x2 glass."""
    dw = 1.65
    dh = 1.55
    z_base = Z_EAVE + 0.72
    y_front = -HD + 1.10
    depth = 1.90
    y_mid = y_front + depth * 0.5

    # Body (brick cheeks and back)
    box(cx, y_mid, z_base + dh * 0.5, dw, depth, dh, "brick")
    # Front ivory surround
    win_w = 1.12
    win_h = 1.18
    zc_win = z_base + 0.22 + win_h * 0.5
    box(cx, y_front - 0.03, zc_win, win_w, 0.06, win_h, "glass")
    # Frame
    box(cx - win_w * 0.5 - 0.06, y_front - 0.06, zc_win, 0.12, 0.12, win_h + 0.10, "ivory")
    box(cx + win_w * 0.5 + 0.06, y_front - 0.06, zc_win, 0.12, 0.12, win_h + 0.10, "ivory")
    box(cx, y_front - 0.08, z_base + 0.17, win_w + 0.34, 0.16, 0.10, "ivory")
    box(cx, y_front - 0.06, z_base + 0.22 + win_h + 0.06, win_w + 0.28, 0.14, 0.12, "ivory")
    # Mullions
    box(cx, y_front - 0.05, zc_win, 0.05, 0.05, win_h, "ivory")
    box(cx, y_front - 0.05, zc_win, win_w, 0.05, 0.05, "ivory")

    # Ivory triangular pediment on front (stacked steps for clean gable)
    ped_h = 0.65
    n_steps = 8
    for i in range(n_steps):
        t = i / float(n_steps)
        sw = (dw + 0.18) * (1.0 - t)
        sz = z_base + dh + (i + 0.5) * (ped_h / n_steps)
        box(cx, y_front - 0.04, sz, sw, 0.12, ped_h / n_steps + 0.02, "ivory")

    # Copper pitched roof planes
    slope_w = math.sqrt((dw * 0.5 + 0.20) ** 2 + (ped_h + 0.10) ** 2)
    ang = math.degrees(math.atan2(ped_h + 0.10, dw * 0.5 + 0.20))
    for sx in (-1, 1):
        box(
            cx + sx * (dw * 0.28 + 0.04),
            y_mid + 0.06,
            z_base + dh + ped_h * 0.52,
            slope_w,
            depth + 0.38,
            0.10,
            "copper",
            ry=sx * ang,
        )
    # Copper ridge cap
    box(cx, y_mid + 0.06, z_base + dh + ped_h + 0.08, 0.12, depth + 0.40, 0.09, "copper")


def build_chimney(cx, cy=0.25):
    """Brick chimney rising through roof with stepped slate cap and 4 dark iron pots."""
    cw = 1.45
    cd = 1.15
    z_bot = Z_RIDGE - 1.5
    z_top = Z_RIDGE + 2.05
    ch = z_top - z_bot
    box(cx, cy, z_bot + ch * 0.5, cw, cd, ch, "brick")
    # Stepped collar/cap
    box(cx, cy, z_top + 0.08, cw + 0.22, cd + 0.22, 0.16, "slate")
    box(cx, cy, z_top + 0.24, cw + 0.36, cd + 0.36, 0.18, "slate")
    # 4 chimney pots (2x2)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box(cx + sx * 0.32, cy + sy * 0.24, z_top + 0.58, 0.24, 0.24, 0.54, "iron")


def build_entrance():
    """Main entrance with stone steps, double wood door, red/ivory striped awning, lanterns."""
    y_face = -HD
    # Stone steps (4 steps)
    for i in range(4):
        step_h = (Z_PLINTH / 4.0) * (i + 1)
        step_d = 1.50 - i * 0.32
        step_w = 2.85 - i * 0.10
        box(0.0, y_face - step_d * 0.5, step_h * 0.5, step_w, step_d, step_h, "stone")

    # Door opening and ivory surround
    dw = 1.42
    dh = 2.38
    zc = Z_PLINTH + dh * 0.5
    box(0.0, y_face - 0.03, zc, dw, 0.08, dh, "wood")
    # Two door leaves seam
    box(0.0, y_face - 0.07, zc, 0.05, 0.04, dh - 0.10, "ivory")
    # Gold handles
    for sx in (-1, 1):
        box(sx * 0.12, y_face - 0.09, Z_PLINTH + 1.08, 0.05, 0.06, 0.22, "gold")
    # Door ivory frame
    box(-dw * 0.5 - 0.08, y_face - 0.07, zc, 0.16, 0.16, dh + 0.08, "ivory")
    box(dw * 0.5 + 0.08, y_face - 0.07, zc, 0.16, 0.16, dh + 0.08, "ivory")
    box(0.0, y_face - 0.09, Z_PLINTH + dh + 0.10, dw + 0.36, 0.20, 0.20, "ivory")

    # Striped red & ivory awning
    n_stripes = 11
    awn_w = 2.86
    stripe_w = awn_w / n_stripes
    awn_d = 1.25
    awn_z = Z_PLINTH + 2.66
    for i in range(n_stripes):
        sx = -awn_w * 0.5 + (i + 0.5) * stripe_w
        mat = "red" if (i % 2 == 0) else "ivory"
        box(sx, y_face - awn_d * 0.5, awn_z, stripe_w, awn_d, 0.08, mat, rx=-26)
        # Front valance
        box(sx, y_face - awn_d + 0.04, awn_z - 0.32, stripe_w, 0.06, 0.22, mat)

    # Flanking wall lanterns
    for sx in (-1, 1):
        lx = sx * 1.18
        lz = Z_PLINTH + 2.02
        box(lx, y_face - 0.18, lz, 0.06, 0.24, 0.06, "iron")
        box(lx, y_face - 0.28, lz - 0.12, 0.18, 0.18, 0.24, "gold")
        box(lx, y_face - 0.28, lz + 0.02, 0.24, 0.24, 0.08, "iron")
        box(lx, y_face - 0.28, lz - 0.26, 0.16, 0.16, 0.06, "iron")


def build_diamond_window(x_sign=1):
    """Diamond-shaped gable window with ivory frame, glass, and cross mullions."""
    x_face = x_sign * HW
    cz = Z_EAVE + ROOF_RISE * 0.44
    size = 1.05
    # Glass diamond
    box(x_face + x_sign * 0.03, 0.0, cz, 0.05, size - 0.18, size - 0.18, "glass", rx=45)
    # Outer ivory diamond frame (4 bars)
    ft = 0.12
    off = (size * 0.5) / math.sqrt(2.0)
    for sy, sz, rot in ((1, 1, 45), (1, -1, -45), (-1, 1, -45), (-1, -1, 45)):
        box(x_face + x_sign * 0.07, sy * off, cz + sz * off, 0.14, size, ft, "ivory", rx=rot)
    # Cross mullions
    box(x_face + x_sign * 0.06, 0.0, cz, 0.06, 0.06, size * 0.86, "ivory")
    box(x_face + x_sign * 0.06, 0.0, cz, 0.06, size * 0.86, 0.06, "ivory")


# ============================================================
# 1. Foundation plinth & main brick wall block
# ============================================================
box(0.0, 0.0, Z_PLINTH * 0.5, W + 0.28, D + 0.28, Z_PLINTH, "stone")
box(0.0, 0.0, Z_PLINTH + (Z_EAVE - Z_PLINTH) * 0.5, W, D, Z_EAVE - Z_PLINTH, "brick")

# ============================================================
# 2. Horizontal string courses (belt courses) & eaves cornice
# ============================================================
for zc in (Z_F2, Z_F3):
    box(0.0, 0.0, zc, W + 0.34, D + 0.34, 0.22, "ivory")
    box(0.0, 0.0, zc - 0.13, W + 0.20, D + 0.20, 0.10, "ivory")

# Eaves cornice (multi-stepped)
box(0.0, 0.0, Z_EAVE + 0.08, W + 0.44, D + 0.44, 0.16, "ivory")
box(0.0, 0.0, Z_EAVE + 0.24, W + 0.62, D + 0.62, 0.18, "ivory")
# Dentil blocks along front eaves
n_dentils = 44
for i in range(n_dentils):
    dx = -HW + 0.22 + i * ((W - 0.44) / (n_dentils - 1))
    box(dx, -HD - 0.18, Z_EAVE - 0.06, 0.16, 0.14, 0.14, "ivory")

# ============================================================
# 3. Corner quoins
# ============================================================
build_quoins()

# ============================================================
# 4. Gable brick triangles (left and right ends)
# ============================================================
n_gable = 22
for i in range(n_gable):
    t = i / float(n_gable)
    gd = D * (1.0 - t)
    gz = Z_EAVE + (i + 0.5) * (ROOF_RISE / n_gable)
    box(0.0, 0.0, gz, W, gd, (ROOF_RISE / n_gable) + 0.03, "brick")

# ============================================================
# 5. Roof slopes, standing seams, ridge cap, gutters, rake trim
# ============================================================
roof_w = W + 0.64
for sy in (-1, 1):
    # Main slate roof slab
    box(
        0.0,
        sy * (HD * 0.5 + 0.12),
        Z_EAVE + ROOF_RISE * 0.5 + 0.04,
        roof_w,
        ROOF_SLOPE_LEN + 0.42,
        0.16,
        "slate",
        rx=-sy * ROOF_PITCH,
    )
    # Standing seams (copper strips running down slope)
    n_seams = 23
    for i in range(n_seams):
        sx = -HW + i * (W / (n_seams - 1))
        box(
            sx,
            sy * (HD * 0.5 + 0.12),
            Z_EAVE + ROOF_RISE * 0.5 + 0.15,
            0.05,
            ROOF_SLOPE_LEN + 0.36,
            0.06,
            "copper",
            rx=-sy * ROOF_PITCH,
        )
    # Copper eaves gutter
    box(0.0, sy * (HD + 0.34), Z_EAVE + 0.28, roof_w + 0.06, 0.18, 0.16, "copper")
    # Ivory gable rake trim on both ends
    for gx in (-1, 1):
        box(
            gx * (HW + 0.26),
            sy * (HD * 0.5 + 0.12),
            Z_EAVE + ROOF_RISE * 0.5 + 0.04,
            0.18,
            ROOF_SLOPE_LEN + 0.48,
            0.22,
            "ivory",
            rx=-sy * ROOF_PITCH,
        )

# Copper ridge cap
box(0.0, 0.0, Z_RIDGE + 0.18, roof_w + 0.08, 0.32, 0.18, "copper")

# ============================================================
# 6. Front windows (7 bays x 3 floors, center ground = door)
# ============================================================
bay_sp = 2.28
front_bays = [-3 * bay_sp, -2 * bay_sp, -bay_sp, 0.0, bay_sp, 2 * bay_sp, 3 * bay_sp]
floor_z_bots = [Z_F1 + 0.72, Z_F2 + 0.72, Z_F3 + 0.72]

for fi, z_bot in enumerate(floor_z_bots):
    for bi, bx in enumerate(front_bays):
        if fi == 0 and bi == 3:
            continue  # Main entrance door
        wall_window_front(bx, z_bot)

# Main entrance
build_entrance()

# ============================================================
# 7. Side windows (3 bays x 3 floors, mirrored left & right)
# ============================================================
side_bays = [-2.95, 0.0, 2.95]
for z_bot in floor_z_bots:
    for by in side_bays:
        wall_window_side(by, z_bot, x_sign=1)
        wall_window_side(by, z_bot, x_sign=-1)

# Diamond gable windows
build_diamond_window(x_sign=1)
build_diamond_window(x_sign=-1)

# ============================================================
# 8. Balconies (front)
# ============================================================
# Floor 2 left & right (spanning 2 bays each)
build_balcony(-2.5 * bay_sp, Z_F2 + 0.56, width=4.45, depth=0.92)
build_balcony(2.5 * bay_sp, Z_F2 + 0.56, width=4.45, depth=0.92)
# Floor 3 center (spanning ~2 bays centered on X=0)
build_balcony(0.0, Z_F3 + 0.56, width=4.45, depth=0.92)

# ============================================================
# 9. Dormers (3 on front roof slope, over bays 2, 4, 6)
# ============================================================
for dx in (-2 * bay_sp, 0.0, 2 * bay_sp):
    build_dormer(dx)

# ============================================================
# 10. Chimneys (2 brick chimneys near ridge)
# ============================================================
build_chimney(-5.65, cy=0.35)
build_chimney(5.65, cy=0.35)

# ============================================================
# 11. Copper downpipes near corners
# ============================================================
for sx in (-1, 1):
    # Front downpipes (just inside quoins)
    px = sx * (HW - 0.80)
    py = -HD - 0.14
    box(px, py, (Z_PLINTH + Z_EAVE) * 0.5, 0.14, 0.14, Z_EAVE - Z_PLINTH + 0.30, "copper")
    for sz in (1.8, 4.1, 6.4, 8.7, 10.4):
        box(px, py + 0.04, sz, 0.22, 0.16, 0.08, "iron")
    # Rear side corner downpipes
    rx = sx * (HW + 0.14)
    ry = HD - 0.22
    box(rx, ry, (Z_PLINTH + Z_EAVE) * 0.5, 0.14, 0.14, Z_EAVE - Z_PLINTH + 0.30, "copper")

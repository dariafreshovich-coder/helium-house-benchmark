# arc05.py - Detailed procedural house for Blender (box() primitive API)
# Main wall block: 18 x 10 m centered at X=Y=0, front faces -Y, Z up, ground=0.

W = 18.0
D = 10.0
HW = W * 0.5   # 9.0
HD = D * 0.5   # 5.0

PLINTH_H = 0.70
WALL_TOP = 10.45
WALL_H = WALL_TOP - PLINTH_H  # 9.75

RIDGE_Z = 14.00
ROOF_RISE = RIDGE_Z - WALL_TOP  # 3.55
ROOF_SLOPE = ROOF_RISE / HD     # 0.71
ROOF_ANG = math.degrees(math.atan2(ROOF_RISE, HD))
ROOF_EAVE_OVER_Y = 0.45
ROOF_OVER_X = 0.32
ROOF_HALF_Y = HD + ROOF_EAVE_OVER_Y  # 5.45
ROOF_HALF_X = HW + ROOF_OVER_X       # 9.32

FRONT_BAYS = [-6.75, -4.50, -2.25, 0.00, 2.25, 4.50, 6.75]
SIDE_BAYS = [-2.70, 0.00, 2.70]

FLOOR_WIN_Z = [2.25, 5.55, 8.75]  # Center Z of glass pane per floor
BELT_Z = [4.00, 7.20]


def make_front_window(cx, cz, face_y=-HD):
    """Detailed front/rear window facing -Y (or +Y if face_y > 0)."""
    s = -1.0 if face_y < 0 else 1.0
    gw, gh = 1.12, 1.84
    ft = 0.09  # frame bar width
    # Glass pane
    box(cx, face_y + s * 0.025, cz, gw, 0.05, gh, "glass")
    # Outer ivory frame (left, right, top, bottom)
    box(cx - gw * 0.5 - ft * 0.5, face_y + s * 0.055, cz, ft, 0.11, gh + 0.06, "ivory")
    box(cx + gw * 0.5 + ft * 0.5, face_y + s * 0.055, cz, ft, 0.11, gh + 0.06, "ivory")
    box(cx, face_y + s * 0.055, cz + gh * 0.5 + ft * 0.5, gw + 2 * ft + 0.06, 0.11, ft, "ivory")
    box(cx, face_y + s * 0.055, cz - gh * 0.5 - ft * 0.5, gw + 2 * ft + 0.06, 0.11, ft, "ivory")
    # Inner cross mullions (1 vertical center, 1 horizontal upper third)
    box(cx, face_y + s * 0.06, cz, 0.065, 0.07, gh, "ivory")
    box(cx, face_y + s * 0.06, cz + gh * 0.16, gw, 0.07, 0.065, "ivory")
    # Projecting lintel hood + keystone
    lintel_z = cz + gh * 0.5 + ft + 0.09
    box(cx, face_y + s * 0.09, lintel_z, gw + 0.42, 0.18, 0.18, "ivory")
    box(cx, face_y + s * 0.12, lintel_z + 0.09, gw + 0.52, 0.24, 0.07, "ivory")
    box(cx, face_y + s * 0.13, lintel_z + 0.02, 0.18, 0.14, 0.20, "ivory")
    # Projecting sill + 2 corbel brackets
    sill_z = cz - gh * 0.5 - ft - 0.06
    box(cx, face_y + s * 0.11, sill_z, gw + 0.44, 0.22, 0.12, "ivory")
    for dx in (-gw * 0.5 - 0.06, gw * 0.5 + 0.06):
        box(cx + dx, face_y + s * 0.08, sill_z - 0.11, 0.14, 0.16, 0.12, "ivory")


def make_side_window(cy, cz, face_x=HW):
    """Detailed side window facing +X (or -X if face_x < 0)."""
    s = 1.0 if face_x > 0 else -1.0
    gw, gh = 1.10, 1.84
    ft = 0.09
    # Glass pane
    box(face_x + s * 0.025, cy, cz, 0.05, gw, gh, "glass")
    # Outer ivory frame
    box(face_x + s * 0.055, cy - gw * 0.5 - ft * 0.5, cz, 0.11, ft, gh + 0.06, "ivory")
    box(face_x + s * 0.055, cy + gw * 0.5 + ft * 0.5, cz, 0.11, ft, gh + 0.06, "ivory")
    box(face_x + s * 0.055, cy, cz + gh * 0.5 + ft * 0.5, 0.11, gw + 2 * ft + 0.06, ft, "ivory")
    box(face_x + s * 0.055, cy, cz - gh * 0.5 - ft * 0.5, 0.11, gw + 2 * ft + 0.06, ft, "ivory")
    # Inner cross mullions
    box(face_x + s * 0.06, cy, cz, 0.07, 0.065, gh, "ivory")
    box(face_x + s * 0.06, cy, cz + gh * 0.16, 0.07, gw, 0.065, "ivory")
    # Projecting lintel hood + keystone
    lintel_z = cz + gh * 0.5 + ft + 0.09
    box(face_x + s * 0.09, cy, lintel_z, 0.18, gw + 0.42, 0.18, "ivory")
    box(face_x + s * 0.12, cy, lintel_z + 0.09, 0.24, gw + 0.52, 0.07, "ivory")
    box(face_x + s * 0.13, cy, lintel_z + 0.02, 0.14, 0.18, 0.20, "ivory")
    # Projecting sill + 2 corbel brackets
    sill_z = cz - gh * 0.5 - ft - 0.06
    box(face_x + s * 0.11, cy, sill_z, 0.22, gw + 0.44, 0.12, "ivory")
    for dy in (-gw * 0.5 - 0.06, gw * 0.5 + 0.06):
        box(face_x + s * 0.08, cy + dy, sill_z - 0.11, 0.16, 0.14, 0.12, "ivory")


def make_balcony(cx, bw, slab_z):
    """Wrought-iron balcony projecting toward -Y with brackets and gold finials."""
    bd = 1.05
    slab_h = 0.14
    by_center = -HD - bd * 0.5
    front_y = -HD - bd
    rail_h = 0.96

    # Deck slab
    box(cx, by_center, slab_z, bw, bd, slab_h, "iron")
    box(cx, by_center, slab_z - slab_h * 0.5 - 0.03, bw - 0.12, bd - 0.10, 0.06, "stone")

    # Angled iron support brackets underneath
    b_ang = 36.0
    b_len = 0.88
    n_brk = 3
    for i in range(n_brk):
        bx = cx + (i - 1) * (bw * 0.38)
        box(bx, -HD - 0.42, slab_z - 0.34, 0.08, b_len, 0.08, "iron", rx=-b_ang)
        box(bx, -HD - 0.04, slab_z - 0.38, 0.10, 0.08, 0.58, "iron")

    # Front railing rails
    rz_bot = slab_z + slab_h * 0.5 + 0.08
    rz_mid = slab_z + slab_h * 0.5 + rail_h - 0.14
    rz_top = slab_z + slab_h * 0.5 + rail_h
    box(cx, front_y + 0.04, rz_bot, bw, 0.06, 0.05, "iron")
    box(cx, front_y + 0.04, rz_mid, bw, 0.05, 0.04, "iron")
    box(cx, front_y + 0.04, rz_top, bw + 0.06, 0.08, 0.06, "iron")

    # Side return rails
    for sx in (-1.0, 1.0):
        px = cx + sx * (bw * 0.5 - 0.04)
        box(px, by_center, rz_bot, 0.06, bd, 0.05, "iron")
        box(px, by_center, rz_mid, 0.05, bd, 0.04, "iron")
        box(px, by_center, rz_top, 0.08, bd, 0.06, "iron")
        # Corner post + gold finial
        box(px, front_y + 0.04, slab_z + slab_h * 0.5 + rail_h * 0.5 + 0.02, 0.09, 0.09, rail_h + 0.06, "iron")
        box(px, front_y + 0.04, rz_top + 0.09, 0.12, 0.12, 0.12, "gold")

    # Front vertical balusters
    n_bal = int(round(bw / 0.16))
    step_x = (bw - 0.16) / max(1, n_bal - 1)
    for i in range(n_bal):
        bx = cx - (bw - 0.16) * 0.5 + i * step_x
        box(bx, front_y + 0.04, (rz_bot + rz_top) * 0.5, 0.04, 0.04, rz_top - rz_bot, "iron")

    # Side vertical balusters
    n_side = 5
    for sx in (-1.0, 1.0):
        px = cx + sx * (bw * 0.5 - 0.04)
        for i in range(1, n_side):
            by = front_y + i * (bd / n_side)
            box(px, by, (rz_bot + rz_top) * 0.5, 0.04, 0.04, rz_top - rz_bot, "iron")


def make_dormer(cx):
    """Front roof dormer with brick cheeks, copper pitched roof, ivory pediment & 4-pane window."""
    front_y = -3.70
    back_y = -1.65
    dy_len = back_y - front_y
    cy = (front_y + back_y) * 0.5

    dw = 1.78
    base_z = 10.65
    eave_z = 12.18
    peak_z = 12.92
    d_rise = peak_z - eave_z
    d_ang = math.degrees(math.atan2(d_rise, dw * 0.5))

    # Dormer body (brick box tucked into main roof slope)
    box(cx, cy, (base_z + eave_z) * 0.5, dw, dy_len, eave_z - base_z, "brick")

    # Triangular brick front & inner gable fill
    slices = 7
    for i in range(slices):
        t = (i + 0.5) / slices
        sz = eave_z + t * d_rise
        sw = dw * (1.0 - t)
        box(cx, cy, sz, max(0.06, sw), dy_len, d_rise / slices + 0.02, "brick")

    # Copper pitched roof slopes
    roof_len_y = dy_len + 0.42
    roof_cy = cy - 0.14
    half_roof_w = dw * 0.5 + 0.22
    slope_len = math.hypot(d_rise + 0.10, half_roof_w)
    for sx in (-1.0, 1.0):
        mid_x = cx + sx * (half_roof_w * 0.5)
        mid_z = peak_z - (d_rise + 0.10) * 0.5 + 0.06
        box(mid_x, roof_cy, mid_z, slope_len, roof_len_y, 0.10, "copper", ry=sx * d_ang)
    # Copper ridge cap
    box(cx, roof_cy, peak_z + 0.09, 0.16, roof_len_y + 0.02, 0.10, "copper")

    # Ivory front gable pediment fascia
    ped_y = front_y - 0.20
    ped_half = dw * 0.5 + 0.20
    ped_slope = math.hypot(d_rise + 0.06, ped_half)
    for sx in (-1.0, 1.0):
        mid_x = cx + sx * (ped_half * 0.5)
        mid_z = peak_z - (d_rise + 0.06) * 0.5 - 0.01
        box(mid_x, ped_y, mid_z, ped_slope, 0.16, 0.14, "ivory", ry=sx * d_ang)
    # Ivory horizontal pediment base cornice
    box(cx, ped_y + 0.04, eave_z - 0.05, dw + 0.42, 0.18, 0.12, "ivory")

    # Dormer window (front facing -Y)
    wgw, wgh = 1.02, 1.04
    wcz = 11.48
    wft = 0.08
    box(cx, front_y - 0.025, wcz, wgw, 0.05, wgh, "glass")
    box(cx - wgw * 0.5 - wft * 0.5, front_y - 0.055, wcz, wft, 0.10, wgh + 0.04, "ivory")
    box(cx + wgw * 0.5 + wft * 0.5, front_y - 0.055, wcz, wft, 0.10, wgh + 0.04, "ivory")
    box(cx, front_y - 0.055, wcz + wgh * 0.5 + wft * 0.5, wgw + 2 * wft + 0.04, 0.10, wft, "ivory")
    box(cx, front_y - 0.08, wcz - wgh * 0.5 - wft * 0.5, wgw + 2 * wft + 0.16, 0.16, wft + 0.04, "ivory")
    # 2x2 cross mullions
    box(cx, front_y - 0.06, wcz, 0.06, 0.06, wgh, "ivory")
    box(cx, front_y - 0.06, wcz, wgw, 0.06, 0.06, "ivory")


def make_chimney(cx, cy):
    """Brick chimney rising through rear roof slope with slate cap and 2x2 iron pots."""
    cw, cd = 1.38, 0.96
    bot_z = 11.60
    top_z = 15.10
    box(cx, cy, (bot_z + top_z) * 0.5, cw, cd, top_z - bot_z, "brick")
    # Lower slate collar
    box(cx, cy, top_z + 0.08, cw + 0.16, cd + 0.16, 0.16, "slate")
    # Upper flared slate cap
    box(cx, cy, top_z + 0.24, cw + 0.30, cd + 0.30, 0.18, "slate")
    # 4 chimney pots in a 2x2 grid
    for dx in (-0.30, 0.30):
        for dy in (-0.20, 0.20):
            box(cx + dx, cy + dy, top_z + 0.58, 0.22, 0.22, 0.52, "iron")
            box(cx + dx, cy + dy, top_z + 0.86, 0.26, 0.26, 0.06, "iron")


# ------------------------------------------------------------------
# 1. BASE PLINTH & MAIN WALL BLOCK
# ------------------------------------------------------------------
box(0.0, 0.0, PLINTH_H * 0.5, W + 0.24, D + 0.24, PLINTH_H, "stone")
box(0.0, 0.0, PLINTH_H + 0.04, W + 0.14, D + 0.14, 0.08, "ivory")

# Main brick body (18 x 10 m)
box(0.0, 0.0, PLINTH_H + WALL_H * 0.5, W, D, WALL_H, "brick")


# ------------------------------------------------------------------
# 2. GABLE END TRIANGLES (left X=-9, right X=+9)
# ------------------------------------------------------------------
n_gable_slices = 28
for sx in (-1.0, 1.0):
    gx = sx * (HW - 0.25)
    for i in range(n_gable_slices):
        t = (i + 0.5) / n_gable_slices
        sz = WALL_TOP + t * ROOF_RISE
        sy_w = D * (1.0 - t)
        box(gx, 0.0, sz, 0.50, max(0.08, sy_w), ROOF_RISE / n_gable_slices + 0.03, "brick")

    # Diamond attic window centered in gable triangle
    wx = sx * HW
    wz = 12.00
    dw_size = 1.08
    # Outer ivory frame rotated 45 degrees about X
    box(wx + sx * 0.04, 0.0, wz, 0.12, dw_size + 0.24, dw_size + 0.24, "ivory", rx=45.0)
    # Recessed dark glass diamond
    box(wx + sx * 0.075, 0.0, wz, 0.07, dw_size - 0.04, dw_size - 0.04, "glass", rx=45.0)
    # Vertical and horizontal ivory cross mullions (unrotated +)
    box(wx + sx * 0.10, 0.0, wz, 0.06, 0.08, dw_size * 1.32, "ivory")
    box(wx + sx * 0.10, 0.0, wz, 0.06, dw_size * 1.32, 0.08, "ivory")


# ------------------------------------------------------------------
# 3. CORNER QUOINS (all 4 vertical corners, 6 courses per story)
# ------------------------------------------------------------------
story_spans = [(PLINTH_H + 0.10, 3.84), (4.16, 7.04), (7.36, 10.16)]
for sx in (-1.0, 1.0):
    for sy in (-1.0, 1.0):
        for (z0, z1) in story_spans:
            n_q = 6
            step_z = (z1 - z0) / n_q
            qh = step_z - 0.055
            for k in range(n_q):
                qz = z0 + (k + 0.5) * step_z
                qlen = 0.84 if (k % 2 == 0) else 0.48
                # Corner block wrapping both faces cleanly
                qx = sx * (HW + 0.09 - qlen * 0.5)
                qy = sy * (HD + 0.09 - qlen * 0.5)
                box(qx, qy, qz, qlen, qlen, qh, "ivory")


# ------------------------------------------------------------------
# 4. HORIZONTAL BELT COURSES & EAVES CORNICE
# ------------------------------------------------------------------
for bz in BELT_Z:
    box(0.0, 0.0, bz - 0.06, W + 0.24, D + 0.24, 0.10, "ivory")
    box(0.0, 0.0, bz + 0.04, W + 0.34, D + 0.34, 0.12, "ivory")

# Main eaves cornice at top of walls
box(0.0, 0.0, WALL_TOP - 0.18, W + 0.28, D + 0.28, 0.12, "ivory")
box(0.0, 0.0, WALL_TOP - 0.06, W + 0.42, D + 0.42, 0.12, "ivory")
box(0.0, 0.0, WALL_TOP + 0.06, W + 0.56, D + 0.56, 0.14, "ivory")


# ------------------------------------------------------------------
# 5. WINDOWS (Front: 20, Left & Right sides: 9 each; Rear plain)
# ------------------------------------------------------------------
for floor_idx, fz in enumerate(FLOOR_WIN_Z):
    for bx in FRONT_BAYS:
        if floor_idx == 0 and abs(bx) < 0.01:
            continue  # Front entrance door bay
        make_front_window(bx, fz, face_y=-HD)

for sx in (-1.0, 1.0):
    for fz in FLOOR_WIN_Z:
        for by in SIDE_BAYS:
            make_side_window(by, fz, face_x=sx * HW)


# ------------------------------------------------------------------
# 6. FRONT ENTRANCE: STEPS, DOUBLE DOORS, TRANSOM, LANTERNS, AWNING
# ------------------------------------------------------------------
# 4 stone steps rising from ground (Z=0) to door landing (Z=PLINTH_H)
step_w = 2.65
n_steps = 4
riser = PLINTH_H / n_steps
for i in range(n_steps):
    sz_top = (n_steps - i) * riser
    # Landing deepest, lower steps stepping outward toward -Y
    depth = 0.72 + i * 0.30
    cy = -HD - depth * 0.5
    box(0.0, cy, sz_top - riser * 0.5, step_w + i * 0.04, depth, riser, "stone")

# Double wood doors in center bay
door_w = 1.46
door_h = 2.15
door_cz = PLINTH_H + door_h * 0.5
# Ivory surround casing
box(-door_w * 0.5 - 0.09, -HD - 0.07, door_cz + 0.18, 0.18, 0.16, door_h + 0.54, "ivory")
box(door_w * 0.5 + 0.09, -HD - 0.07, door_cz + 0.18, 0.18, 0.16, door_h + 0.54, "ivory")
box(0.0, -HD - 0.08, PLINTH_H + door_h + 0.42, door_w + 0.42, 0.18, 0.14, "ivory")
# Door leaves (left and right wood)
for sx in (-1.0, 1.0):
    lx = sx * (door_w * 0.25 + 0.015)
    box(lx, -HD - 0.03, door_cz, door_w * 0.5 - 0.04, 0.08, door_h, "wood")
    # Recessed lower panel border feel
    box(lx, -HD - 0.06, PLINTH_H + 0.62, door_w * 0.30, 0.04, 0.76, "wood")
    # Gold handles near center seam
    box(sx * 0.11, -HD - 0.09, PLINTH_H + 1.02, 0.06, 0.06, 0.16, "gold")
# Center door mullion seam
box(0.0, -HD - 0.05, door_cz, 0.04, 0.08, door_h, "ivory")
# Transom glass above door
box(0.0, -HD - 0.04, PLINTH_H + door_h + 0.19, door_w, 0.06, 0.32, "glass")
box(0.0, -HD - 0.07, PLINTH_H + door_h + 0.03, door_w + 0.10, 0.10, 0.06, "ivory")
box(0.0, -HD - 0.06, PLINTH_H + door_h + 0.19, 0.06, 0.08, 0.32, "ivory")

# Flanking wall-mounted lanterns (gold body + iron bracket/cap)
for sx in (-1.0, 1.0):
    lx = sx * 1.12
    lz = 2.52
    box(lx, -HD - 0.12, lz + 0.18, 0.06, 0.24, 0.06, "iron")
    box(lx, -HD - 0.22, lz + 0.14, 0.20, 0.20, 0.07, "iron")
    box(lx, -HD - 0.22, lz, 0.16, 0.16, 0.24, "gold")
    box(lx, -HD - 0.22, lz - 0.14, 0.18, 0.18, 0.06, "iron")

# Striped red & ivory awning over entrance
n_stripes = 9
awning_w = 2.88
stripe_w = awning_w / n_stripes
awn_y0 = -HD
awn_y1 = -HD - 1.24
awn_z0 = 3.62
awn_z1 = 2.94
awn_rise = awn_z0 - awn_z1
awn_run = awn_y0 - awn_y1
awn_len = math.hypot(awn_rise, awn_run)
awn_ang = math.degrees(math.atan2(awn_rise, awn_run))
awn_cy = (awn_y0 + awn_y1) * 0.5
awn_cz = (awn_z0 + awn_z1) * 0.5

for i in range(n_stripes):
    sx = -awning_w * 0.5 + (i + 0.5) * stripe_w
    mat = "red" if (i % 2 == 0) else "ivory"
    box(sx, awn_cy, awn_cz, stripe_w + 0.005, awn_len, 0.08, mat, rx=awn_ang)
    # Front hanging valance stripe
    box(sx, awn_y1 + 0.03, awn_z1 - 0.13, stripe_w + 0.005, 0.06, 0.26, mat)

# Thin iron awning side support rods
for sx in (-1.0, 1.0):
    box(sx * (awning_w * 0.5 - 0.06), -HD - 0.58, awn_z1 + 0.04, 0.05, 1.16, 0.05, "iron")


# ------------------------------------------------------------------
# 7. THREE WROUGHT-IRON BALCONIES (Front elevation)
# ------------------------------------------------------------------
# Floor 1 left & right (spanning bays 1-2 and 6-7)
make_balcony(-5.625, 3.85, 4.18)
make_balcony(5.625, 3.85, 4.18)
# Floor 2 center (spanning center of bay 3 to center of bay 5)
make_balcony(0.0, 4.42, 7.38)


# ------------------------------------------------------------------
# 8. MAIN SLATE ROOF, STANDING SEAMS, RAKE MOLDINGS, COPPER RIDGE & GUTTERS
# ------------------------------------------------------------------
slope_len = ROOF_HALF_Y / math.cos(math.radians(ROOF_ANG))
roof_thickness = 0.22
for sy in (-1.0, 1.0):
    mid_y = sy * (ROOF_HALF_Y * 0.5)
    mid_z = RIDGE_Z - (ROOF_HALF_Y * ROOF_SLOPE) * 0.5
    ang = -sy * ROOF_ANG
    # Main slate slab
    box(0.0, mid_y, mid_z, ROOF_HALF_X * 2.0, slope_len, roof_thickness, "slate", rx=ang)
    # Standing seam ribs along X
    n_ribs = 29
    rib_span = (ROOF_HALF_X * 2.0) - 0.60
    for i in range(n_ribs):
        rx_pos = -rib_span * 0.5 + i * (rib_span / (n_ribs - 1))
        box(rx_pos, mid_y, mid_z + 0.12, 0.07, slope_len - 0.02, 0.09, "slate", rx=ang)

    # Ivory gable rake cornice moldings on left and right edges
    for sx in (-1.0, 1.0):
        box(sx * (ROOF_HALF_X - 0.08), mid_y, mid_z - 0.02, 0.26, slope_len + 0.14, 0.28, "ivory", rx=ang)

    # Copper eaves gutter along front & rear roof edge
    eave_y = sy * (ROOF_HALF_Y + 0.04)
    eave_z = RIDGE_Z - ROOF_HALF_Y * ROOF_SLOPE - 0.02
    box(0.0, eave_y, eave_z, ROOF_HALF_X * 2.0 + 0.10, 0.20, 0.18, "copper")

# Copper ridge cap
box(0.0, 0.0, RIDGE_Z + 0.16, ROOF_HALF_X * 2.0 + 0.08, 0.28, 0.18, "copper")


# ------------------------------------------------------------------
# 9. FOUR COPPER DOWNSPOUTS (front & rear near outer quoins)
# ------------------------------------------------------------------
for sx in (-1.0, 1.0):
    for sy in (-1.0, 1.0):
        px = sx * 8.12
        py = sy * (HD + 0.15)
        eave_z = RIDGE_Z - ROOF_HALF_Y * ROOF_SLOPE - 0.05
        # Main vertical pipe
        box(px, py, eave_z * 0.5, 0.13, 0.13, eave_z, "copper")
        # Top swan-neck elbow connecting gutter to vertical pipe
        box(px, sy * (HD + 0.30), eave_z - 0.04, 0.14, 0.36, 0.14, "copper")
        # Mounting strap collars
        for sz in (1.8, 4.0, 6.2, 8.4):
            box(px, py, sz, 0.20, 0.18, 0.09, "copper")


# ------------------------------------------------------------------
# 10. THREE FRONT DORMERS (aligned above bays 2, 4, 6)
# ------------------------------------------------------------------
for dx in (-4.50, 0.00, 4.50):
    make_dormer(dx)


# ------------------------------------------------------------------
# 11. TWO CHIMNEYS (rear slope near ridge)
# ------------------------------------------------------------------
make_chimney(-5.30, 0.85)
make_chimney(5.30, 0.85)

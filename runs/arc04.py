# arc04.py - Procedural classic 3-story brick house

W = 18.0
D = 10.0
HX = W * 0.5
HY = D * 0.5

PLINTH_H = 0.72
FLOOR_H = 3.24
WALL_TOP = PLINTH_H + 3 * FLOOR_H  # 10.44
CORNICE_TOP = WALL_TOP + 0.36      # 10.80
ROOF_RISE = 3.50
Z_RIDGE = WALL_TOP + 0.16 + ROOF_RISE  # 14.10
Z_EAVE_BASE = WALL_TOP + 0.16          # 10.60
ROOF_ANGLE = math.degrees(math.atan2(ROOF_RISE, HY))  # ~34.99 deg
ROOF_SLOPE_RAD = math.radians(ROOF_ANGLE)
COS_R = math.cos(ROOF_SLOPE_RAD)
SIN_R = math.sin(ROOF_SLOPE_RAD)
TAN_R = ROOF_RISE / HY

FLOOR_ZS = [PLINTH_H + i * FLOOR_H for i in range(3)]
FRONT_BAYS = [-6.9, -4.6, -2.3, 0.0, 2.3, 4.6, 6.9]
SIDE_BAYS = [-2.85, 0.0, 2.85]


def make_front_window(cx, floor_z):
    y0 = -HY
    win_w = 1.24
    win_h = 2.02
    sill_z = floor_z + 0.50
    cz = sill_z + win_h * 0.5

    # Glass backing (4 panes visually via cross mullions)
    box(cx, y0 - 0.025, cz, win_w - 0.12, 0.05, win_h - 0.12, "glass")

    # Outer ivory frame
    ft = 0.12
    fd = 0.11
    box(cx - (win_w - ft) * 0.5, y0 - fd * 0.5, cz, ft, fd, win_h, "ivory")
    box(cx + (win_w - ft) * 0.5, y0 - fd * 0.5, cz, ft, fd, win_h, "ivory")
    box(cx, y0 - fd * 0.5, sill_z + win_h - ft * 0.5, win_w, fd, ft, "ivory")
    box(cx, y0 - fd * 0.5, sill_z + ft * 0.5, win_w, fd, ft, "ivory")

    # Inner mullions (vertical center + horizontal transom slightly above mid)
    box(cx, y0 - 0.058, cz, 0.065, 0.045, win_h - ft, "ivory")
    transom_z = sill_z + win_h * 0.56
    box(cx, y0 - 0.058, transom_z, win_w - ft, 0.045, 0.065, "ivory")

    # Outer surround trim (pilaster strips)
    trim_w = 0.11
    trim_d = 0.08
    box(cx - win_w * 0.5 - trim_w * 0.5, y0 - trim_d * 0.5, cz, trim_w, trim_d, win_h, "ivory")
    box(cx + win_w * 0.5 + trim_w * 0.5, y0 - trim_d * 0.5, cz, trim_w, trim_d, win_h, "ivory")

    # Sill + apron + 2 corbel brackets
    sill_w = win_w + 0.42
    box(cx, y0 - 0.13, sill_z - 0.06, sill_w, 0.26, 0.12, "ivory")
    box(cx, y0 - 0.08, sill_z - 0.17, win_w + 0.20, 0.16, 0.10, "ivory")
    box(cx - win_w * 0.42, y0 - 0.10, sill_z - 0.20, 0.16, 0.20, 0.16, "ivory")
    box(cx + win_w * 0.42, y0 - 0.10, sill_z - 0.20, 0.16, 0.20, 0.16, "ivory")

    # Lintel + cornice cap + keystone
    lz = sill_z + win_h
    box(cx, y0 - 0.09, lz + 0.10, win_w + 0.30, 0.18, 0.20, "ivory")
    box(cx, y0 - 0.13, lz + 0.24, win_w + 0.46, 0.26, 0.09, "ivory")
    box(cx, y0 - 0.12, lz + 0.12, 0.24, 0.24, 0.26, "ivory")


def make_side_window(cy, floor_z, side):
    # side = +1 for right (+X), -1 for left (-X)
    x0 = side * HX
    win_w = 1.28
    win_h = 2.02
    sill_z = floor_z + 0.50
    cz = sill_z + win_h * 0.5

    # Glass backing
    box(x0 + side * 0.025, cy, cz, 0.05, win_w - 0.12, win_h - 0.12, "glass")

    # Outer ivory frame
    ft = 0.12
    fd = 0.11
    box(x0 + side * fd * 0.5, cy - (win_w - ft) * 0.5, cz, fd, ft, win_h, "ivory")
    box(x0 + side * fd * 0.5, cy + (win_w - ft) * 0.5, cz, fd, ft, win_h, "ivory")
    box(x0 + side * fd * 0.5, cy, sill_z + win_h - ft * 0.5, fd, win_w, ft, "ivory")
    box(x0 + side * fd * 0.5, cy, sill_z + ft * 0.5, fd, win_w, ft, "ivory")

    # Inner mullions
    box(x0 + side * 0.058, cy, cz, 0.045, 0.065, win_h - ft, "ivory")
    transom_z = sill_z + win_h * 0.56
    box(x0 + side * 0.058, cy, transom_z, 0.045, win_w - ft, 0.065, "ivory")

    # Outer surround trim
    trim_w = 0.11
    trim_d = 0.08
    box(x0 + side * trim_d * 0.5, cy - win_w * 0.5 - trim_w * 0.5, cz, trim_d, trim_w, win_h, "ivory")
    box(x0 + side * trim_d * 0.5, cy + win_w * 0.5 + trim_w * 0.5, cz, trim_d, trim_w, win_h, "ivory")

    # Sill + apron + 2 corbel brackets
    sill_w = win_w + 0.42
    box(x0 + side * 0.13, cy, sill_z - 0.06, 0.26, sill_w, 0.12, "ivory")
    box(x0 + side * 0.08, cy, sill_z - 0.17, 0.16, win_w + 0.20, 0.10, "ivory")
    box(x0 + side * 0.10, cy - win_w * 0.42, sill_z - 0.20, 0.20, 0.16, 0.16, "ivory")
    box(x0 + side * 0.10, cy + win_w * 0.42, sill_z - 0.20, 0.20, 0.16, 0.16, "ivory")

    # Lintel + cornice cap + keystone
    lz = sill_z + win_h
    box(x0 + side * 0.09, cy, lz + 0.10, 0.18, win_w + 0.30, 0.20, "ivory")
    box(x0 + side * 0.13, cy, lz + 0.24, 0.26, win_w + 0.46, 0.09, "ivory")
    box(x0 + side * 0.12, cy, lz + 0.12, 0.24, 0.24, 0.26, "ivory")


def make_quoins():
    courses = 6
    band_top_gap = 0.22
    quoin_h = (FLOOR_H - band_top_gap - 0.04) / courses
    quoin_thick = 0.08
    for sx in (-1, 1):
        for sy in (-1, 1):
            for fl in range(3):
                z_base = FLOOR_ZS[fl] + 0.10
                for c in range(courses):
                    zc = z_base + (c + 0.5) * quoin_h
                    bh = quoin_h - 0.045
                    # Alternate long/short along X and Y
                    if c % 2 == 0:
                        len_x = 0.72
                        len_y = 0.46
                    else:
                        len_x = 0.46
                        len_y = 0.72
                    # Block facing X wall (front/rear face)
                    qx = sx * (HX - len_x * 0.5 + quoin_thick)
                    qy = sy * (HY + quoin_thick * 0.5)
                    box(qx, qy, zc, len_x, quoin_thick, bh, "ivory")
                    # Block facing Y wall (side face)
                    qx2 = sx * (HX + quoin_thick * 0.5)
                    qy2 = sy * (HY - len_y * 0.5 + quoin_thick)
                    box(qx2, qy2, zc, quoin_thick, len_y, bh, "ivory")


def make_belt_and_cornice():
    # Two intermediate belt courses between floors
    for fl in (1, 2):
        zb = FLOOR_ZS[fl]
        box(0.0, 0.0, zb - 0.07, W + 0.28, D + 0.28, 0.08, "ivory")
        box(0.0, 0.0, zb + 0.04, W + 0.36, D + 0.36, 0.14, "ivory")
        box(0.0, 0.0, zb + 0.14, W + 0.44, D + 0.44, 0.07, "ivory")

    # Main top cornice
    zc = WALL_TOP
    box(0.0, 0.0, zc - 0.06, W + 0.34, D + 0.34, 0.10, "ivory")
    box(0.0, 0.0, zc + 0.06, W + 0.48, D + 0.48, 0.14, "ivory")
    box(0.0, 0.0, zc + 0.20, W + 0.68, D + 0.68, 0.14, "ivory")

    # Subtle dentils under front & rear cornice
    for i in range(44):
        dx = -8.6 + i * (17.2 / 43.0)
        box(dx, -HY - 0.18, zc - 0.14, 0.14, 0.12, 0.10, "ivory")
        box(dx, HY + 0.18, zc - 0.14, 0.14, 0.12, 0.10, "ivory")
    for i in range(24):
        dy = -4.6 + i * (9.2 / 23.0)
        box(-HX - 0.18, dy, zc - 0.14, 0.12, 0.14, 0.10, "ivory")
        box(HX + 0.18, dy, zc - 0.14, 0.12, 0.14, 0.10, "ivory")


def make_front_entrance():
    y0 = -HY
    # 4 stone steps rising from z=0 to PLINTH_H (0.72)
    step_h = PLINTH_H / 4.0
    step_w = 2.95
    for i in range(4):
        # i=0 bottom step, i=3 top landing
        sz = (i + 0.5) * step_h
        sd = 1.72 - i * 0.32
        sy = y0 - sd * 0.5
        box(0.0, sy, sz, step_w - i * 0.0, sd, step_h, "stone")

    # Double doors inside ivory surround
    door_w = 1.48
    door_h = 2.26
    z0 = PLINTH_H
    cz = z0 + door_h * 0.5

    # Surround frame
    box(-door_w * 0.5 - 0.10, y0 - 0.06, cz, 0.20, 0.12, door_h + 0.16, "ivory")
    box(door_w * 0.5 + 0.10, y0 - 0.06, cz, 0.20, 0.12, door_h + 0.16, "ivory")
    box(0.0, y0 - 0.07, z0 + door_h + 0.10, door_w + 0.44, 0.14, 0.20, "ivory")

    # Two wooden door leaves
    leaf_w = (door_w - 0.04) * 0.5
    for side in (-1, 1):
        lx = side * (leaf_w * 0.5 + 0.015)
        box(lx, y0 - 0.03, cz, leaf_w, 0.06, door_h, "wood")
        # Raised lower panel
        box(lx, y0 - 0.055, z0 + 0.52, leaf_w - 0.18, 0.03, 0.72, "wood")
        # Upper glass pane
        box(lx, y0 - 0.055, z0 + 1.56, leaf_w - 0.20, 0.03, 0.86, "glass")
        # Gold door handle
        box(side * 0.11, y0 - 0.085, z0 + 0.96, 0.045, 0.05, 0.14, "gold")

    # Center mullion / astragal strip
    box(0.0, y0 - 0.05, cz, 0.04, 0.05, door_h, "ivory")

    # Striped awning (11 stripes: 6 red, 5 ivory)
    n_stripes = 11
    awning_w = 2.24
    sw = awning_w / n_stripes
    awning_len = 1.08
    awning_ang = 26.0
    arad = math.radians(awning_ang)
    z_top = z0 + door_h + 0.24
    dy_mid = awning_len * 0.5 * math.cos(arad)
    dz_mid = awning_len * 0.5 * math.sin(arad)
    y_mid = y0 - dy_mid
    z_mid = z_top - dz_mid
    y_front = y0 - awning_len * math.cos(arad)
    z_front = z_top - awning_len * math.sin(arad)

    for i in range(n_stripes):
        sx = -awning_w * 0.5 + (i + 0.5) * sw
        mat = "red" if i % 2 == 0 else "ivory"
        # Sloped canopy stripe
        box(sx, y_mid, z_mid, sw + 0.002, awning_len, 0.05, mat, rx=awning_ang)
        # Front vertical valance stripe
        box(sx, y_front - 0.015, z_front - 0.13, sw + 0.002, 0.04, 0.26, mat)

    # Iron awning side bars
    for side in (-1, 1):
        ax = side * (awning_w * 0.5 + 0.02)
        box(ax, y_mid, z_front - 0.04, 0.035, awning_len * math.cos(arad), 0.035, "iron")
        box(ax, y_front, z_front - 0.12, 0.035, 0.035, 0.24, "iron")

    # Two wall lanterns flanking the door
    for side in (-1, 1):
        lx = side * 1.18
        lz = z0 + 1.56
        # Bracket backplate + arm
        box(lx, y0 - 0.025, lz + 0.08, 0.10, 0.05, 0.22, "iron")
        box(lx, y0 - 0.13, lz + 0.12, 0.04, 0.22, 0.04, "iron")
        # Lantern housing
        box(lx, y0 - 0.22, lz - 0.04, 0.18, 0.18, 0.28, "gold")
        # Corner iron frame bars
        for dx in (-0.09, 0.09):
            for dy in (-0.09, 0.09):
                box(lx + dx, y0 - 0.22 + dy, lz - 0.04, 0.028, 0.028, 0.30, "iron")
        # Cap & bottom finial
        box(lx, y0 - 0.22, lz + 0.12, 0.24, 0.24, 0.05, "iron")
        box(lx, y0 - 0.22, lz + 0.18, 0.14, 0.14, 0.07, "iron")
        box(lx, y0 - 0.22, lz - 0.20, 0.22, 0.22, 0.04, "iron")
        box(lx, y0 - 0.22, lz - 0.26, 0.06, 0.06, 0.09, "iron")


def make_balcony(cx, width, floor_z):
    y0 = -HY
    depth = 0.94
    deck_t = 0.12
    z_deck = floor_z + 0.20
    rail_h = 0.94
    y_front = y0 - depth

    # Deck slab
    box(cx, y0 - depth * 0.5, z_deck, width, depth, deck_t, "iron")

    # 2 diagonal support brackets underneath
    for side in (-1, 1):
        bx = cx + side * (width * 0.31)
        box(bx, y0 - 0.36, z_deck - 0.32, 0.08, 0.86, 0.08, "iron", rx=-42)
        box(bx, y0 - 0.05, z_deck - 0.36, 0.10, 0.10, 0.56, "iron")

    # Top and bottom horizontal rails (front & sides)
    z_top = z_deck + deck_t * 0.5 + rail_h
    z_sub = z_top - 0.12
    z_bot = z_deck + deck_t * 0.5 + 0.08

    for zr, th in ((z_top, 0.05), (z_sub, 0.03), (z_bot, 0.035)):
        box(cx, y_front + 0.03, zr, width, 0.05, th, "iron")
        box(cx - width * 0.5 + 0.03, y0 - depth * 0.5, zr, 0.05, depth, th, "iron")
        box(cx + width * 0.5 - 0.03, y0 - depth * 0.5, zr, 0.05, depth, th, "iron")

    # Front corner posts with gold finial balls
    post_h = rail_h + 0.10
    z_post = z_deck + deck_t * 0.5 + post_h * 0.5
    for side in (-1, 1):
        px = cx + side * (width * 0.5 - 0.03)
        box(px, y_front + 0.03, z_post, 0.075, 0.075, post_h, "iron")
        box(px, y_front + 0.03, z_post + post_h * 0.5 + 0.06, 0.11, 0.11, 0.11, "gold")
        # Rear wall posts
        box(px, y0 - 0.04, z_post, 0.065, 0.065, post_h, "iron")

    # Vertical balusters along front
    n_bal = max(12, int(round(width / 0.15)))
    bh = rail_h - 0.08
    bz = z_deck + deck_t * 0.5 + 0.08 + bh * 0.5
    for i in range(1, n_bal):
        bx = cx - width * 0.5 + i * (width / n_bal)
        box(bx, y_front + 0.03, bz, 0.028, 0.028, bh, "iron")

    # Vertical balusters along sides
    n_side = 5
    for i in range(1, n_side):
        by = y0 - i * (depth / n_side)
        box(cx - width * 0.5 + 0.03, by, bz, 0.028, 0.028, bh, "iron")
        box(cx + width * 0.5 - 0.03, by, bz, 0.028, 0.028, bh, "iron")


def make_gables_and_attic_windows():
    # Stacked horizontal brick strips for clean exact triangular gable walls
    n_strips = 28
    sh = ROOF_RISE / n_strips
    for side in (-1, 1):
        gx = side * (HX - 0.18)
        for i in range(n_strips):
            zc = Z_EAVE_BASE + (i + 0.5) * sh
            frac = 1.0 - (i + 0.5) / n_strips
            gw = max(0.24, D * frac - 0.06)
            box(gx, 0.0, zc, 0.36, gw, sh + 0.01, "brick")

        # Diamond attic window centered on gable wall
        wx = side * HX
        wz = Z_EAVE_BASE + ROOF_RISE * 0.42
        size = 1.12
        ft = 0.13
        # Glass
        box(wx + side * 0.03, 0.0, wz, 0.05, size - ft, size - ft, "glass", rx=45)
        # Ivory outer frame (4 rotated bars)
        half = (size - ft) * 0.5
        for sign in (-1, 1):
            # Local offsets in YZ rotated 45 deg
            dy = sign * half * math.cos(math.radians(45))
            dz = sign * half * math.sin(math.radians(45))
            box(wx + side * 0.07, -dz, wz + dy, 0.12, size, ft, "ivory", rx=45)
            box(wx + side * 0.07, dy, wz + dz, 0.12, ft, size, "ivory", rx=45)
        # Cross mullions inside diamond (horizontal & vertical)
        box(wx + side * 0.075, 0.0, wz, 0.08, size * 1.12, 0.07, "ivory")
        box(wx + side * 0.075, 0.0, wz, 0.08, 0.07, size * 1.12, "ivory")


def make_main_roof():
    overhang_x = 0.36
    overhang_y = 0.44
    roof_w = W + 2 * overhang_x
    half_span_y = HY + overhang_y
    slope_len = half_span_y / COS_R
    roof_thick = 0.16

    for sy in (-1, 1):
        # Front slope sy = -1 -> rx = +ROOF_ANGLE
        # Rear slope sy = +1 -> rx = -ROOF_ANGLE
        rx = -sy * ROOF_ANGLE
        cy = sy * half_span_y * 0.5
        cz = Z_RIDGE - (half_span_y * 0.5) * TAN_R + (roof_thick * 0.5) * COS_R
        box(0.0, cy, cz, roof_w, slope_len, roof_thick, "slate", rx=rx)

        # Raised standing seams along roof slope
        n_seams = 22
        for i in range(n_seams):
            sx = -roof_w * 0.5 + 0.16 + i * ((roof_w - 0.32) / (n_seams - 1))
            box(sx, cy, cz + 0.08 * COS_R, 0.055, slope_len, 0.06, "slate", rx=rx)

        # Copper gutter at eave
        gy = sy * (half_span_y + 0.02)
        gz = Z_RIDGE - half_span_y * TAN_R - 0.02
        box(0.0, gy, gz, roof_w + 0.06, 0.14, 0.16, "copper")

        # Ivory bargeboard / rake trim at both gable ends
        for sx in (-1, 1):
            bx = sx * (HX + overhang_x - 0.06)
            box(bx, cy, cz - 0.12, 0.16, slope_len + 0.06, 0.24, "ivory", rx=rx)

    # Copper ridge cap
    box(0.0, 0.0, Z_RIDGE + 0.12, roof_w + 0.08, 0.34, 0.20, "copper")

    # 4 vertical copper downspouts (2 front, 2 rear)
    for sx in (-1, 1):
        for sy in (-1, 1):
            dx = sx * 8.22
            dy = sy * (HY + 0.14)
            dh = Z_EAVE_BASE - 0.08
            box(dx, dy, dh * 0.5, 0.11, 0.11, dh, "copper")
            # Hopper box at top
            box(dx, dy + sy * 0.04, dh - 0.22, 0.24, 0.22, 0.26, "copper")
            # Mounting straps
            for sz in (1.4, 3.6, 5.8, 8.0, 9.8):
                box(dx, dy, sz, 0.16, 0.15, 0.06, "iron")


def make_dormer(cx):
    dw = 1.78
    y_front = -3.72
    z_bot = 11.20
    z_eave = 12.64
    z_peak = 13.48
    rise = z_peak - z_eave
    roof_back_y = -0.35

    # Front brick face
    box(cx, y_front + 0.10, (z_bot + z_eave) * 0.5, dw, 0.20, z_eave - z_bot, "brick")

    # Tapered dormer side cheeks (stacked horizontal strips from front back to main roof)
    n_strips = 14
    sh = (z_eave - z_bot) / n_strips
    for i in range(n_strips):
        zc = z_bot + (i + 0.5) * sh
        # Main roof Y at height zc (front slope y < 0)
        y_hit = -(Z_RIDGE - zc) / TAN_R
        if y_hit > y_front + 0.05:
            slen = y_hit - y_front
            sy = y_front + slen * 0.5
            box(cx, sy, zc, dw - 0.02, slen, sh + 0.02, "brick")

    # Triangular brick gable infill under copper roof
    n_g = 10
    gh = rise / n_g
    for i in range(n_g):
        zc = z_eave + (i + 0.5) * gh
        frac = 1.0 - (i + 0.5) / n_g
        gw = max(0.18, dw * frac - 0.04)
        y_hit = -(Z_RIDGE - zc) / TAN_R
        slen = max(0.4, y_hit - y_front)
        box(cx, y_front + slen * 0.5, zc, gw, slen, gh + 0.02, "brick")

    # Front dormer window (square-ish, 2x2 cross mullions)
    win_w = 1.04
    win_h = 1.12
    wz = z_bot + 0.16 + win_h * 0.5
    box(cx, y_front - 0.025, wz, win_w - 0.10, 0.05, win_h - 0.10, "glass")
    ft = 0.10
    box(cx - (win_w - ft) * 0.5, y_front - 0.045, wz, ft, 0.09, win_h, "ivory")
    box(cx + (win_w - ft) * 0.5, y_front - 0.045, wz, ft, 0.09, win_h, "ivory")
    box(cx, y_front - 0.045, wz + win_h * 0.5 - ft * 0.5, win_w, 0.09, ft, "ivory")
    box(cx, y_front - 0.045, wz - win_h * 0.5 + ft * 0.5, win_w, 0.09, ft, "ivory")
    # Cross mullions
    box(cx, y_front - 0.05, wz, 0.055, 0.05, win_h - ft, "ivory")
    box(cx, y_front - 0.05, wz, win_w - ft, 0.05, 0.055, "ivory")
    # Sill
    box(cx, y_front - 0.08, wz - win_h * 0.5 - 0.04, win_w + 0.24, 0.18, 0.09, "ivory")

    # Ivory pediment front face & horizontal cornice
    box(cx, y_front - 0.08, z_eave + 0.03, dw + 0.34, 0.18, 0.10, "ivory")
    half_pw = dw * 0.5 + 0.20
    slope_ang = math.degrees(math.atan2(rise, dw * 0.5))
    s_rad = math.radians(slope_ang)
    roof_depth = (roof_back_y - y_front) + 0.36
    roof_cy = (y_front - 0.22 + roof_back_y + 0.14) * 0.5
    slope_w = (half_pw) / math.cos(s_rad)

    # Recessed ivory tympanum strips
    for i in range(6):
        zc = z_eave + 0.08 + (i + 0.5) * ((rise - 0.10) / 6.0)
        frac = 1.0 - (i + 0.5) / 6.0
        box(cx, y_front - 0.03, zc, dw * frac * 0.88, 0.08, (rise - 0.10) / 6.0 + 0.01, "ivory")

    # Copper pitched dormer roof (left and right slopes) + ivory front bargeboard
    for sx in (-1, 1):
        # sx=-1 left slope (z increases with x -> ry = -slope_ang)
        # sx=+1 right slope (z decreases with x -> ry = +slope_ang)
        ry = sx * slope_ang
        rx_c = cx + sx * (half_pw * 0.5)
        rz_c = z_peak - (half_pw * 0.5) * math.tan(s_rad) + 0.08
        box(rx_c, roof_cy, rz_c, slope_w, roof_depth, 0.11, "copper", ry=ry)
        # Standing seams on dormer copper roof
        for j in range(4):
            sy = y_front - 0.06 + j * (roof_depth - 0.24) / 3.0
            box(rx_c, sy, rz_c + 0.06, slope_w, 0.045, 0.05, "copper", ry=ry)
        # Ivory front pediment bargeboard
        box(rx_c, y_front - 0.16, rz_c - 0.06, slope_w + 0.04, 0.14, 0.14, "ivory", ry=ry)

    # Dormer copper ridge cap
    box(cx, roof_cy, z_peak + 0.09, 0.18, roof_depth + 0.04, 0.12, "copper")


def make_chimney(cx):
    cy = 0.55
    cw = 1.44
    cd = 0.96
    z_bot = Z_RIDGE - 1.4
    z_cap = Z_RIDGE + 1.55
    shaft_h = z_cap - z_bot

    # Brick shaft
    box(cx, cy, z_bot + shaft_h * 0.5, cw, cd, shaft_h, "brick")
    # Corbelled brick band just under cap
    box(cx, cy, z_cap - 0.14, cw + 0.12, cd + 0.12, 0.16, "brick")
    # Stepped slate cap
    box(cx, cy, z_cap + 0.06, cw + 0.28, cd + 0.26, 0.18, "slate")
    box(cx, cy, z_cap + 0.19, cw + 0.14, cd + 0.14, 0.10, "slate")

    # 2x2 grid of iron chimney pots
    for sx in (-1, 1):
        for sy in (-1, 1):
            px = cx + sx * 0.34
            py = cy + sy * 0.22
            box(px, py, z_cap + 0.44, 0.26, 0.26, 0.42, "iron")
            box(px, py, z_cap + 0.67, 0.32, 0.32, 0.07, "iron")


def build_house():
    # Stone plinth base
    box(0.0, 0.0, PLINTH_H * 0.5, W + 0.24, D + 0.24, PLINTH_H, "stone")

    # Main brick wall block (18 x 10 m)
    wall_h = WALL_TOP - PLINTH_H
    box(0.0, 0.0, PLINTH_H + wall_h * 0.5, W, D, wall_h, "brick")

    # Corner quoins
    make_quoins()

    # Belt courses, cornice, dentils
    make_belt_and_cornice()

    # Front windows (7 bays x 3 floors, skip Bay 4 on floor 0 for door)
    for fl, fz in enumerate(FLOOR_ZS):
        for bx in FRONT_BAYS:
            if fl == 0 and bx == 0.0:
                continue
            make_front_window(bx, fz)

    # Side windows (left mirrors right: 3 bays x 3 floors)
    for side in (-1, 1):
        for fz in FLOOR_ZS:
            for by in SIDE_BAYS:
                make_side_window(by, fz, side)

    # Front entrance door, steps, awning, lanterns
    make_front_entrance()

    # Three balconies on front facade
    # 2nd floor left (Bays 1-2) and right (Bays 6-7)
    make_balcony(-5.75, 4.02, FLOOR_ZS[1])
    make_balcony(5.75, 4.02, FLOOR_ZS[1])
    # 3rd floor center (spanning Bay 3 center to Bay 5 center)
    make_balcony(0.0, 4.62, FLOOR_ZS[2])

    # Gables and diamond attic windows
    make_gables_and_attic_windows()

    # Main slate roof, standing seams, copper ridge/gutters, downspouts
    make_main_roof()

    # Three copper-roofed dormers centered over Bays 2, 4, 6
    for dx in (-4.6, 0.0, 4.6):
        make_dormer(dx)

    # Two brick chimneys with slate caps and 2x2 iron pots
    make_chimney(-5.5)
    make_chimney(5.5)


build_house()

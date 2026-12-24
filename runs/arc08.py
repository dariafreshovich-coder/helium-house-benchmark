# Procedural reconstruction of arcade.png
# Coordinate system: Z up, ground Z=0, main wall block 18 x 10 m centered at X=Y=0, front faces -Y.

W = 18.0
D = 10.0
HW = W * 0.5
HD = D * 0.5

# Vertical levels (Z)
Z_GROUND = 0.0
Z_PLINTH = 0.72

Z_F1_BOT = Z_PLINTH
Z_F1_TOP = 3.74
Z_B1_TOP = 4.00

Z_F2_BOT = Z_B1_TOP
Z_F2_TOP = 6.96
Z_B2_TOP = 7.22

Z_F3_BOT = Z_B2_TOP
Z_F3_TOP = 10.12
Z_CORNICE_TOP = 10.48

# Roof geometry
ROOF_OVERHANG_X = 0.38
ROOF_OVERHANG_Y = 0.42
ROOF_HW = HW + ROOF_OVERHANG_X
ROOF_HD = HD + ROOF_OVERHANG_Y
Z_RIDGE = 13.80
ROOF_RISE = Z_RIDGE - Z_CORNICE_TOP
ROOF_SLOPE_LEN = math.sqrt(ROOF_HD * ROOF_HD + ROOF_RISE * ROOF_RISE)
ROOF_DEG = math.degrees(math.atan2(ROOF_RISE, ROOF_HD))
ROOF_SIN = ROOF_RISE / ROOF_SLOPE_LEN
ROOF_COS = ROOF_HD / ROOF_SLOPE_LEN
ROOF_T = 0.12

# Window bay centers
FRONT_BAYS = [-7.05, -4.70, -2.35, 0.0, 2.35, 4.70, 7.05]
SIDE_BAYS = [-2.85, 0.0, 2.85]


def roof_z(y):
    return Z_RIDGE - abs(y) * (ROOF_RISE / ROOF_HD)


def roof_y(z):
    return (Z_RIDGE - z) * (ROOF_HD / ROOF_RISE)


def add_wall_box(face, u, v, n_in, n_out, su, sv, m):
    # face: 'front' (-Y), 'rear' (+Y), 'right' (+X), 'left' (-X)
    depth = n_out - n_in
    nm = (n_in + n_out) * 0.5
    if face == 'front':
        box(u, -HD - nm, v, su, depth, sv, m)
    elif face == 'rear':
        box(u, HD + nm, v, su, depth, sv, m)
    elif face == 'right':
        box(HW + nm, u, v, depth, su, sv, m)
    elif face == 'left':
        box(-HW - nm, u, v, depth, su, sv, m)


def build_plinth_and_steps():
    # Main stone foundation plinth slightly proud of brick walls
    box(0.0, 0.0, Z_PLINTH * 0.5 - 0.03, W + 0.22, D + 0.22, Z_PLINTH - 0.06, 'stone')
    box(0.0, 0.0, Z_PLINTH - 0.03, W + 0.26, D + 0.26, 0.06, 'stone')

    # Front stone entrance steps (4 risers to reach Z=0.72)
    sw = 2.86
    riser = Z_PLINTH / 4.0
    treads = [
        (4, -5.00, -5.44),
        (3, -5.44, -5.75),
        (2, -5.75, -6.06),
        (1, -6.06, -6.37),
    ]
    for level, y_back, y_front in treads:
        top_z = level * riser
        d_step = y_back - y_front
        yc = (y_back + y_front) * 0.5
        # Solid step body
        box(0.0, yc, (top_z - 0.04) * 0.5, sw, d_step, top_z - 0.04, 'stone')
        # Projecting tread nosing slab
        box(0.0, yc - 0.015, top_z - 0.02, sw + 0.04, d_step + 0.03, 0.04, 'stone')


def build_main_walls():
    # Core brick block from plinth top to cornice bottom
    core_h = Z_CORNICE_TOP - Z_PLINTH
    box(0.0, 0.0, Z_PLINTH + core_h * 0.5, W, D, core_h, 'brick')

    # Gable triangle walls (left and right ends) smoothly stepped beneath roof slopes
    slice_h = 0.06
    z_start = Z_CORNICE_TOP - 0.02
    z_end = Z_RIDGE - 0.06
    n_slices = int((z_end - z_start) / slice_h) + 1
    for i in range(n_slices):
        zb = z_start + i * slice_h
        zt = min(zb + slice_h + 0.008, Z_RIDGE)
        zm = (zb + zt) * 0.5
        hz = zt - zb
        half_span = min(HD, roof_y(zb) - 0.02)
        if half_span > 0.06:
            gw = half_span * 2.0
            box(-HW + 0.25, 0.0, zm, 0.50, gw, hz, 'brick')
            box(HW - 0.25, 0.0, zm, 0.50, gw, hz, 'brick')


def build_belt_and_cornice():
    # Two continuous string/belt courses wrapping all 4 walls
    for z_top in (Z_B1_TOP, Z_B2_TOP):
        z_bot = z_top - 0.26
        # Lower soffit fillet
        box(0.0, 0.0, z_bot + 0.035, W + 0.26, D + 0.26, 0.07, 'ivory')
        # Main middle band
        box(0.0, 0.0, z_bot + 0.125, W + 0.34, D + 0.34, 0.11, 'ivory')
        # Upper projecting cap
        box(0.0, 0.0, z_top - 0.04, W + 0.42, D + 0.42, 0.08, 'ivory')

    # Main horizontal eave cornice wrapping all 4 walls (forms pediment base on gable ends)
    z0 = Z_F3_TOP
    box(0.0, 0.0, z0 + 0.06, W + 0.28, D + 0.28, 0.12, 'ivory')
    box(0.0, 0.0, z0 + 0.17, W + 0.44, D + 0.44, 0.10, 'ivory')
    box(0.0, 0.0, z0 + 0.29, W + 0.76, D + 0.76, 0.14, 'ivory')

    # Sloping gable pediment rake cornices (left and right ends)
    rake_len = ROOF_SLOPE_LEN + 0.08
    for sx in (-1.0, 1.0):
        # Frieze / inner backing board sitting flush against gable face
        for sy in (-1.0, 1.0):
            yc = sy * ROOF_HD * 0.5
            zc_base = Z_RIDGE - ROOF_HD * 0.5 * (ROOF_RISE / ROOF_HD)
            rx = -sy * ROOF_DEG
            ny = sy * ROOF_SIN
            nz = ROOF_COS
            # Lower inner molding
            off1 = -0.17
            box(sx * (HW + 0.09), yc + ny * off1, zc_base + nz * off1, 0.20, rake_len - 0.16, 0.14, 'ivory', rx=rx)
            # Outer projecting corona bargeboard
            off2 = -0.07
            box(sx * (HW + 0.20), yc + ny * off2, zc_base + nz * off2, 0.36, rake_len, 0.14, 'ivory', rx=rx)


def build_quoins():
    # Alternating long-short raised ivory quoins on all 4 corners, 5 per floor
    floors = [
        (Z_F1_BOT, Z_F1_TOP),
        (Z_F2_BOT, Z_F2_TOP),
        (Z_F3_BOT, Z_F3_TOP),
    ]
    out_p = 0.10
    long_x = 0.78
    short_x = 0.44
    long_y = 0.72
    short_y = 0.40

    for z_bot, z_top in floors:
        fh = z_top - z_bot
        n_q = 5
        gap = 0.15
        qh = (fh - (n_q - 1) * gap) / n_q
        for i in range(n_q):
            zc = z_bot + i * (qh + gap) + qh * 0.5
            is_long_x = (i % 2 == 0)
            lx = long_x if is_long_x else short_x
            ly = short_y if is_long_x else long_y
            for sx in (-1.0, 1.0):
                for sy in (-1.0, 1.0):
                    # Interlocking corner L-block built from 2 overlapping crisp boxes
                    wx = lx + out_p
                    cx = sx * (HW + out_p - wx * 0.5)
                    box(cx, sy * (HD + out_p * 0.5), zc, wx, out_p + 0.04, qh, 'ivory')

                    wy = ly + out_p
                    cy = sy * (HD + out_p - wy * 0.5)
                    box(sx * (HW + out_p * 0.5), cy, zc, out_p + 0.04, wy, qh, 'ivory')


def build_diamond_gable_windows():
    # Diamond windows centered in left & right gable triangles with '+' crossbars
    s_glass = 0.86
    b_frame = 0.16
    r_mid = s_glass * 0.5 + b_frame * 0.5
    bar_len = s_glass + b_frame * 2.0
    inv_s2 = 1.0 / math.sqrt(2.0)
    diag = (s_glass + b_frame) * math.sqrt(2.0)
    zc = 11.96

    for sx in (-1.0, 1.0):
        # Glass square rotated 45 degrees about X
        box(sx * (HW + 0.02), 0.0, zc, 0.04, s_glass, s_glass, 'glass', rx=45.0)

        # 4 outer ivory frame bars rotated +-45 deg around X
        edges = [
            (r_mid * inv_s2, r_mid * inv_s2, -45.0),
            (-r_mid * inv_s2, -r_mid * inv_s2, -45.0),
            (-r_mid * inv_s2, r_mid * inv_s2, 45.0),
            (r_mid * inv_s2, -r_mid * inv_s2, 45.0),
        ]
        for dy, dz, rx in edges:
            # Main surround
            box(sx * (HW + 0.065), dy, zc + dz, 0.13, bar_len, b_frame, 'ivory', rx=rx)
            # Outer stepped trim lip
            box(sx * (HW + 0.125), dy * 1.05, zc + dz * 1.05, 0.06, bar_len + 0.08, b_frame * 0.65, 'ivory', rx=rx)

        # Inner '+' vertical and horizontal mullions
        box(sx * (HW + 0.055), 0.0, zc, 0.06, 0.06, diag, 'ivory')
        box(sx * (HW + 0.055), 0.0, zc, 0.06, diag, 0.06, 'ivory')


def build_roof():
    # Main pitched slate roof slabs + standing seam ribs
    rw = ROOF_HW * 2.0
    for sy in (-1.0, 1.0):
        rx = -sy * ROOF_DEG
        ny = sy * ROOF_SIN
        nz = ROOF_COS
        yc = sy * ROOF_HD * 0.5
        zc = Z_RIDGE - ROOF_HD * 0.5 * (ROOF_RISE / ROOF_HD)
        # Main slate deck
        off = ROOF_T * 0.5
        box(0.0, yc + ny * off, zc + nz * off, rw, ROOF_SLOPE_LEN + 0.04, ROOF_T, 'slate', rx=rx)

        # Standing seam metal ribs running eave to ridge
        n_ribs = 25
        rib_span = rw - 0.16
        rib_step = rib_span / (n_ribs - 1)
        off_r = ROOF_T + 0.028
        for i in range(n_ribs):
            rx_pos = -rib_span * 0.5 + i * rib_step
            box(rx_pos, yc + ny * off_r, zc + nz * off_r, 0.05, ROOF_SLOPE_LEN, 0.06, 'slate', rx=rx)

        # Copper eave gutter along full width
        gy = sy * (ROOF_HD + 0.03)
        box(0.0, gy, Z_CORNICE_TOP - 0.05, rw + 0.04, 0.16, 0.15, 'copper')
        box(0.0, sy * (ROOF_HD + 0.10), Z_CORNICE_TOP - 0.01, rw + 0.06, 0.04, 0.18, 'copper')

        # Copper ridge flashing wing
        ry_f = sy * 0.12
        rz_f = Z_RIDGE + ROOF_T * ROOF_COS + 0.01
        box(0.0, ry_f, rz_f, rw + 0.06, 0.30, 0.07, 'copper', rx=rx)

    # Copper ridge cap crest
    box(0.0, 0.0, Z_RIDGE + ROOF_T * ROOF_COS + 0.09, rw + 0.08, 0.18, 0.12, 'copper')


def build_downspouts():
    # Patina green copper downspouts at all 4 outer corners
    px = HW + 0.14
    py = HD + 0.22
    pipe_z_bot = 0.16
    pipe_z_top = Z_CORNICE_TOP - 0.12
    pipe_h = pipe_z_top - pipe_z_bot
    pipe_zc = (pipe_z_bot + pipe_z_top) * 0.5

    strap_zs = [1.50, 3.00, 4.80, 6.20, 8.00, 9.50]

    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            # Vertical downspout pipe
            box(sx * px, sy * py, pipe_zc, 0.11, 0.11, pipe_h, 'copper')
            # Bottom kick-out shoe near ground
            box(sx * px, sy * (py + 0.06), 0.13, 0.12, 0.18, 0.10, 'copper', rx=-sy * 25.0)
            # Top hopper head & elbow entering gutter
            box(sx * px, sy * py, Z_CORNICE_TOP - 0.14, 0.20, 0.19, 0.18, 'copper')
            box(sx * px, sy * (py + 0.12), Z_CORNICE_TOP - 0.08, 0.11, 0.24, 0.11, 'copper')
            # Mounting strap collars
            for sz in strap_zs:
                box(sx * px, sy * py, sz, 0.15, 0.15, 0.05, 'copper')


def build_window(face, u, z_bot, z_top):
    # Standard stately Georgian window with sill, corbels, jambs, sash, mullion, transom, lintel cap
    wg = 1.12
    hg = 1.82
    sill_z_bot = z_bot + 0.34
    sill_h = 0.14
    z_g_bot = sill_z_bot + sill_h
    z_g_top = z_g_bot + hg
    z_g_mid = (z_g_bot + z_g_top) * 0.5

    jamb_w = 0.22
    casing_w = wg + jamb_w * 2.0
    sill_w = casing_w + 0.14
    cap_w = casing_w + 0.18

    # Glass pane proud of solid brick wall
    add_wall_box(face, u, z_g_mid, 0.0, 0.03, wg, hg, 'glass')

    # Inner ivory sash frame
    sash_t = 0.05
    add_wall_box(face, u - (wg * 0.5 - sash_t * 0.5), z_g_mid, 0.03, 0.07, sash_t, hg, 'ivory')
    add_wall_box(face, u + (wg * 0.5 - sash_t * 0.5), z_g_mid, 0.03, 0.07, sash_t, hg, 'ivory')
    add_wall_box(face, u, z_g_bot + sash_t * 0.5, 0.03, 0.07, wg, sash_t, 'ivory')
    add_wall_box(face, u, z_g_top - sash_t * 0.5, 0.03, 0.07, wg, sash_t, 'ivory')

    # Center vertical mullion + upper-third horizontal transom
    add_wall_box(face, u, z_g_mid, 0.03, 0.07, 0.055, hg, 'ivory')
    z_transom = z_g_bot + hg * 0.64
    add_wall_box(face, u, z_transom, 0.03, 0.07, wg, 0.055, 'ivory')

    # Outer ivory vertical jamb pilasters
    add_wall_box(face, u - (wg * 0.5 + jamb_w * 0.5), z_g_mid, 0.0, 0.11, jamb_w, hg, 'ivory')
    add_wall_box(face, u + (wg * 0.5 + jamb_w * 0.5), z_g_mid, 0.0, 0.11, jamb_w, hg, 'ivory')

    # Projecting window sill + two supporting corbel blocks
    add_wall_box(face, u, sill_z_bot + sill_h * 0.5, 0.0, 0.22, sill_w, sill_h, 'ivory')
    corbel_off = wg * 0.5 + jamb_w * 0.48
    add_wall_box(face, u - corbel_off, sill_z_bot - 0.08, 0.0, 0.16, 0.16, 0.16, 'ivory')
    add_wall_box(face, u + corbel_off, sill_z_bot - 0.08, 0.0, 0.16, 0.16, 0.16, 'ivory')

    # Header frieze + projecting flat lintel cornice cap
    add_wall_box(face, u, z_g_top + 0.085, 0.0, 0.12, casing_w, 0.17, 'ivory')
    add_wall_box(face, u, z_g_top + 0.225, 0.0, 0.21, cap_w, 0.11, 'ivory')


def build_all_windows():
    floors = [
        (Z_F1_BOT, Z_F1_TOP),
        (Z_F2_BOT, Z_F2_TOP),
        (Z_F3_BOT, Z_F3_TOP),
    ]
    for f_idx, (zb, zt) in enumerate(floors):
        # Front windows (skip center bay on ground floor for entrance door)
        for bx in FRONT_BAYS:
            if f_idx == 0 and abs(bx) < 0.01:
                continue
            build_window('front', bx, zb, zt)
        # Left & right side windows (mirrored)
        for by in SIDE_BAYS:
            build_window('right', by, zb, zt)
            build_window('left', by, zb, zt)


def build_dormer(cx):
    y_front = -4.55
    dw = 1.66
    hdw = dw * 0.5
    z_eave = 12.60
    z_peak = 13.28
    ped_rise = z_peak - z_eave

    # Brick side cheek walls running back into the main roof slope
    y_eave_meet = -roof_y(z_eave)
    y_peak_meet = -roof_y(z_peak)
    cheek_t = 0.18
    step_y = 0.10
    n_y = int((y_eave_meet - y_front) / step_y) + 1
    for i in range(n_y):
        yc = y_front + (i + 0.5) * step_y
        if yc > y_eave_meet + 0.15:
            break
        zr = roof_z(yc) - 0.14
        hz = z_eave - zr
        if hz > 0.04:
            box(cx - hdw + cheek_t * 0.5, yc, zr + hz * 0.5, cheek_t, step_y + 0.015, hz, 'brick')
            box(cx + hdw - cheek_t * 0.5, yc, zr + hz * 0.5, cheek_t, step_y + 0.015, hz, 'brick')

    # Solid triangular roof infill behind eave-meet so no gaps under dormer gable
    box(cx, (y_front + y_eave_meet) * 0.5, z_eave - 0.08, dw - 0.04, (y_eave_meet - y_front) + 0.10, 0.22, 'brick')
    y_back_fill = y_peak_meet + 0.15
    n_tri = 14
    dz = ped_rise / n_tri
    for i in range(n_tri):
        zb = z_eave + i * dz
        zt = zb + dz + 0.008
        frac = 1.0 - (i + 0.5) / n_tri
        tw = max(0.08, dw * frac)
        yf = y_front - 0.02
        yb = -roof_y(zb) + 0.12
        if yb > yf:
            box(cx, (yf + yb) * 0.5, (zb + zt) * 0.5, tw, yb - yf, zt - zb, 'brick')

    # Dormer front ivory wall & surround
    z_front_bot = roof_z(y_front) - 0.08
    front_h = z_eave - z_front_bot
    box(cx, y_front + 0.06, z_front_bot + front_h * 0.5, dw + 0.06, 0.20, front_h, 'ivory')

    # Dormer window (2x2 panes)
    wg = 1.04
    hg = 1.06
    z_wg_bot = 11.24
    z_wg_mid = z_wg_bot + hg * 0.5
    box(cx, y_front - 0.055, z_wg_mid, wg, 0.04, hg, 'glass')
    # Window sill
    box(cx, y_front - 0.09, z_wg_bot - 0.055, wg + 0.26, 0.14, 0.11, 'ivory')
    # Inner sash rim
    st = 0.05
    box(cx - (wg * 0.5 - st * 0.5), y_front - 0.08, z_wg_mid, st, 0.05, hg, 'ivory')
    box(cx + (wg * 0.5 - st * 0.5), y_front - 0.08, z_wg_mid, st, 0.05, hg, 'ivory')
    box(cx, y_front - 0.08, z_wg_bot + st * 0.5, wg, 0.05, st, 'ivory')
    box(cx, y_front - 0.08, z_wg_bot + hg - st * 0.5, wg, 0.05, st, 'ivory')
    # Cross mullions
    box(cx, y_front - 0.08, z_wg_mid, 0.05, 0.05, hg, 'ivory')
    box(cx, y_front - 0.08, z_wg_mid + 0.02, wg, 0.05, 0.05, 'ivory')

    # Horizontal cornice frieze above dormer window
    box(cx, y_front - 0.06, z_eave - 0.06, dw + 0.28, 0.26, 0.12, 'ivory')
    box(cx, y_front - 0.11, z_eave + 0.02, dw + 0.40, 0.34, 0.08, 'ivory')

    # Stepped ivory pediment tympanum triangle
    n_ped = 16
    pdz = ped_rise / n_ped
    for i in range(n_ped):
        zb = z_eave + i * pdz
        zt = zb + pdz + 0.006
        frac = 1.0 - (i + 0.5) / n_ped
        pw = max(0.06, (dw + 0.12) * frac)
        box(cx, y_front - 0.03, (zb + zt) * 0.5, pw, 0.16, zt - zb, 'ivory')

    # Sloping ivory pediment rake trim & copper dormer roof slopes
    roof_hw = hdw + 0.26
    d_rise = z_peak - (z_eave - 0.04)
    d_slope_len = math.sqrt(roof_hw * roof_hw + d_rise * d_rise)
    d_deg = math.degrees(math.atan2(d_rise, roof_hw))
    d_sin = d_rise / d_slope_len
    d_cos = roof_hw / d_slope_len

    y_r_front = y_front - 0.36
    y_r_back = y_peak_meet + 0.18
    r_depth = y_r_back - y_r_front
    r_yc = (y_r_front + y_r_back) * 0.5

    for sx in (-1.0, 1.0):
        ry = sx * d_deg
        xc = cx + sx * roof_hw * 0.5
        zc = z_peak - roof_hw * 0.5 * (d_rise / roof_hw)
        nx = sx * d_sin
        nz = d_cos
        # Ivory sloping bargeboard cornice directly under copper overhang
        box(xc - nx * 0.055, y_front - 0.13, zc - nz * 0.055, d_slope_len + 0.02, 0.30, 0.10, 'ivory', ry=ry)
        # Patina copper dormer roof slope
        box(xc + nx * 0.045, r_yc, zc + nz * 0.045, d_slope_len + 0.08, r_depth, 0.09, 'copper', ry=ry)

    # Copper dormer ridge cap
    box(cx, r_yc, z_peak + 0.09, 0.16, r_depth + 0.02, 0.10, 'copper')


def build_dormers():
    for cx in (-4.70, 0.0, 4.70):
        build_dormer(cx)


def build_chimney(cx):
    cy = 0.62
    cw = 1.20
    cd = 1.04
    z_bot = 12.10
    z_shaft_top = 14.95

    # Brick shaft sunk cleanly into rear roof slope
    sh = z_shaft_top - z_bot
    box(cx, cy, z_bot + sh * 0.5, cw, cd, sh, 'brick')

    # Recessed/stepped necking collar & projecting slate cap slab
    box(cx, cy, z_shaft_top - 0.04, cw + 0.10, cd + 0.10, 0.08, 'slate')
    box(cx, cy, z_shaft_top + 0.09, cw + 0.24, cd + 0.24, 0.18, 'slate')
    z_cap_top = z_shaft_top + 0.18

    # 2 x 2 grid of dark iron chimney pots with rim collars
    for ox in (-0.30, 0.30):
        for oy in (-0.24, 0.24):
            pot_h = 0.56
            box(cx + ox, cy + oy, z_cap_top + pot_h * 0.5, 0.24, 0.24, pot_h, 'iron')
            box(cx + ox, cy + oy, z_cap_top + pot_h - 0.04, 0.30, 0.30, 0.08, 'iron')
            box(cx + ox, cy + oy, z_cap_top + 0.04, 0.28, 0.28, 0.08, 'iron')


def build_chimneys():
    build_chimney(-5.25)
    build_chimney(5.25)


def build_balcony(x0, x1, z_deck_top, bracket_xs):
    bw = x1 - x0
    xc = (x0 + x1) * 0.5
    bd = 1.00
    y_back = -HD
    y_front = y_back - bd
    yc = (y_back + y_front) * 0.5

    # Dark iron deck slab flush with belt course top
    deck_t = 0.14
    box(xc, yc, z_deck_top - deck_t * 0.5, bw, bd, deck_t, 'iron')
    # Subtle outer fascia rim
    box(xc, y_front - 0.015, z_deck_top - deck_t * 0.5, bw + 0.06, 0.05, deck_t + 0.04, 'iron')

    # Angled diagonal iron support brackets under deck anchored to brick piers
    b_dy = 0.88
    b_dz = 0.68
    b_len = math.sqrt(b_dy * b_dy + b_dz * b_dz)
    b_deg = math.degrees(math.atan2(b_dz, b_dy))
    for bx in bracket_xs:
        box(bx, y_back - b_dy * 0.5, z_deck_top - deck_t - b_dz * 0.5, 0.09, b_len, 0.09, 'iron', rx=b_deg)
        # Small wall mounting plate
        box(bx, y_back - 0.03, z_deck_top - deck_t - b_dz + 0.04, 0.13, 0.06, 0.16, 'iron')

    # Railing enclosure
    rh = 1.00
    z_rail_top = z_deck_top + rh
    z_rail_sub = z_rail_top - 0.12
    z_rail_bot = z_deck_top + 0.09
    z_post_mid = z_deck_top + rh * 0.5

    # Corner posts
    for px in (x0 + 0.03, x1 - 0.03):
        box(px, y_front + 0.03, z_post_mid, 0.065, 0.065, rh, 'iron')
        box(px, y_back - 0.03, z_post_mid, 0.065, 0.065, rh, 'iron')
        # Gold ball finials on outer front corner posts
        box(px, y_front + 0.03, z_rail_top + 0.065, 0.095, 0.095, 0.095, 'gold')
        box(px, y_front + 0.03, z_rail_top + 0.065, 0.08, 0.08, 0.08, 'gold', rz=45.0)
        # Smaller gold caps on wall-return posts
        box(px, y_back - 0.03, z_rail_top + 0.04, 0.075, 0.075, 0.075, 'gold')

    # Front horizontal rails (top, sub-top, bottom)
    box(xc, y_front + 0.03, z_rail_top, bw, 0.065, 0.05, 'iron')
    box(xc, y_front + 0.03, z_rail_sub, bw, 0.04, 0.035, 'iron')
    box(xc, y_front + 0.03, z_rail_bot, bw, 0.04, 0.035, 'iron')

    # Left & right side return horizontal rails
    for px in (x0 + 0.03, x1 - 0.03):
        box(px, yc, z_rail_top, 0.065, bd, 0.05, 'iron')
        box(px, yc, z_rail_sub, 0.04, bd, 0.035, 'iron')
        box(px, yc, z_rail_bot, 0.04, bd, 0.035, 'iron')

    # Front vertical iron balusters
    bal_h = z_rail_top - z_rail_bot
    bal_zc = (z_rail_top + z_rail_bot) * 0.5
    front_span = bw - 0.14
    n_front = max(2, int(front_span / 0.14))
    step_f = front_span / n_front
    for i in range(1, n_front):
        bx = x0 + 0.07 + i * step_f
        box(bx, y_front + 0.03, bal_zc, 0.03, 0.03, bal_h, 'iron')

    # Side vertical balusters
    side_span = bd - 0.12
    n_side = max(2, int(side_span / 0.145))
    step_s = side_span / n_side
    for px in (x0 + 0.03, x1 - 0.03):
        for i in range(1, n_side):
            by = y_front + 0.06 + i * step_s
            box(px, by, bal_zc, 0.03, 0.03, bal_h, 'iron')


def build_balconies():
    # Floor 2 left balcony (bays 1 & 2)
    build_balcony(-8.00, -3.80, Z_B1_TOP, [-7.95, -5.875, -3.80])
    # Floor 2 right balcony (bays 6 & 7)
    build_balcony(3.80, 8.00, Z_B1_TOP, [3.80, 5.875, 7.95])
    # Floor 3 center balcony (spanning center of bay 3 through center of bay 5)
    build_balcony(-2.40, 2.40, Z_B2_TOP, [-1.175, 1.175])


def build_entrance():
    # Ivory doorway surround pilasters & header
    door_w = 1.32
    door_h = 2.08
    z_bot = Z_PLINTH
    z_door_top = z_bot + door_h
    z_transom_top = 3.30
    pil_w = 0.24
    total_h = z_transom_top - z_bot

    box(-(door_w * 0.5 + pil_w * 0.5), -HD - 0.06, z_bot + total_h * 0.5, pil_w, 0.14, total_h, 'ivory')
    box(door_w * 0.5 + pil_w * 0.5, -HD - 0.06, z_bot + total_h * 0.5, pil_w, 0.14, total_h, 'ivory')
    # Top door header bar
    box(0.0, -HD - 0.07, z_transom_top + 0.09, door_w + pil_w * 2.0 + 0.12, 0.16, 0.18, 'ivory')
    # Threshold sill
    box(0.0, -HD - 0.06, z_bot + 0.04, door_w + pil_w * 2.0 + 0.04, 0.16, 0.08, 'stone')

    # Glass transom above double doors
    tr_h = z_transom_top - z_door_top - 0.08
    tr_zc = z_door_top + 0.08 + tr_h * 0.5
    box(0.0, -HD - 0.02, tr_zc, door_w, 0.04, tr_h, 'glass')
    box(0.0, -HD - 0.06, z_door_top + 0.04, door_w + 0.04, 0.12, 0.08, 'ivory')
    box(0.0, -HD - 0.04, tr_zc, 0.055, 0.06, tr_h, 'ivory')

    # Warm brown wood double doors with panel molding & gold handles
    leaf_w = (door_w - 0.03) * 0.5
    for sx in (-1.0, 1.0):
        lx = sx * (leaf_w * 0.5 + 0.015)
        box(lx, -HD - 0.02, z_bot + door_h * 0.5, leaf_w, 0.05, door_h, 'wood')
        # Raised stiles & rails molding forming upper + lower panels
        box(lx - leaf_w * 0.36, -HD - 0.05, z_bot + door_h * 0.5, 0.09, 0.025, door_h - 0.10, 'wood')
        box(lx + leaf_w * 0.36, -HD - 0.05, z_bot + door_h * 0.5, 0.09, 0.025, door_h - 0.10, 'wood')
        box(lx, -HD - 0.05, z_bot + 0.14, leaf_w - 0.04, 0.025, 0.18, 'wood')
        box(lx, -HD - 0.05, z_bot + 0.88, leaf_w - 0.04, 0.025, 0.16, 'wood')
        box(lx, -HD - 0.05, z_door_top - 0.12, leaf_w - 0.04, 0.025, 0.16, 'wood')
        # Gold door handle near center seam
        box(sx * 0.11, -HD - 0.07, z_bot + 1.02, 0.045, 0.04, 0.24, 'gold')
    # Dark center seam astragal
    box(0.0, -HD - 0.04, z_bot + door_h * 0.5, 0.03, 0.05, door_h, 'iron')

    # Sloped red-and-ivory striped awning above entrance
    aw_w = 2.20
    n_stripes = 11
    sw = aw_w / n_stripes
    y_aw_back = -HD
    y_aw_front = -HD - 1.02
    z_aw_back = 3.56
    z_aw_front = 2.96
    dy_aw = y_aw_back - y_aw_front
    dz_aw = z_aw_back - z_aw_front
    aw_len = math.sqrt(dy_aw * dy_aw + dz_aw * dz_aw)
    aw_deg = math.degrees(math.atan2(dz_aw, dy_aw))
    aw_yc = (y_aw_back + y_aw_front) * 0.5
    aw_zc = (z_aw_back + z_aw_front) * 0.5

    for i in range(n_stripes):
        sx_pos = -aw_w * 0.5 + (i + 0.5) * sw
        mat = 'red' if (i % 2 == 0) else 'ivory'
        box(sx_pos, aw_yc, aw_zc, sw + 0.002, aw_len, 0.055, mat, rx=aw_deg)
        # Front vertical valance drop matching stripe pattern
        box(sx_pos, y_aw_front, z_aw_front - 0.10, sw + 0.002, 0.05, 0.20, mat)

    # Dark iron support side arms under awning
    for sx in (-1.0, 1.0):
        ax = sx * (aw_w * 0.5 - 0.04)
        box(ax, aw_yc, z_aw_front - 0.03, 0.04, dy_aw, 0.04, 'iron')
        box(ax, y_aw_back - 0.45, z_aw_front - 0.18, 0.035, 0.94, 0.035, 'iron', rx=18.0)

    # Flanking glowing gold wall lanterns inside iron frames
    for sx in (-1.0, 1.0):
        lx = sx * 1.28
        ly = -HD - 0.24
        lz = 2.52
        # Wall mount bracket arm & backplate
        box(lx, -HD - 0.02, lz + 0.06, 0.12, 0.04, 0.26, 'iron')
        box(lx, -HD - 0.13, lz + 0.14, 0.04, 0.24, 0.04, 'iron')
        # Warm glowing gold lantern glass box
        box(lx, ly, lz, 0.19, 0.19, 0.28, 'gold')
        # 4 corner cage bars
        for ox in (-0.095, 0.095):
            for oy in (-0.095, 0.095):
                box(lx + ox, ly + oy, lz, 0.025, 0.025, 0.30, 'iron')
        # Base plate & bottom finial
        box(lx, ly, lz - 0.16, 0.22, 0.22, 0.04, 'iron')
        box(lx, ly, lz - 0.21, 0.08, 0.08, 0.08, 'iron')
        # Stepped pyramid lantern cap
        box(lx, ly, lz + 0.16, 0.28, 0.28, 0.045, 'iron')
        box(lx, ly, lz + 0.21, 0.18, 0.18, 0.055, 'iron')
        box(lx, ly, lz + 0.26, 0.07, 0.07, 0.06, 'iron')


def build_all():
    build_plinth_and_steps()
    build_main_walls()
    build_belt_and_cornice()
    build_quoins()
    build_diamond_gable_windows()
    build_roof()
    build_downspouts()
    build_all_windows()
    build_dormers()
    build_chimneys()
    build_balconies()
    build_entrance()


build_all()

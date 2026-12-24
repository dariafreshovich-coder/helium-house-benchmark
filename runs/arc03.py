# Procedural reconstruction of arcade.png (Z up, ground 0, main block 18x10 centered at XY=0, front -Y)

W = 18.0
D = 10.0
HW = 9.0
HD = 5.0

PLINTH_H = 0.66
FLOOR_CLEAR_H = 2.85
BAND_H = 0.24
CORNICE_H = 0.32

Z_F1 = PLINTH_H
Z_B1 = Z_F1 + FLOOR_CLEAR_H
Z_F2 = Z_B1 + BAND_H
Z_B2 = Z_F2 + FLOOR_CLEAR_H
Z_F3 = Z_B2 + BAND_H
Z_EAVES = Z_F3 + FLOOR_CLEAR_H
Z_WALL_TOP = Z_EAVES + CORNICE_H

ROOF_DEG = 32.0
ROOF_RAD = math.radians(ROOF_DEG)
ROOF_SIN = math.sin(ROOF_RAD)
ROOF_COS = math.cos(ROOF_RAD)
ROOF_TAN = math.tan(ROOF_RAD)

ROOF_OH_X = 0.36
ROOF_OH_Y = 0.40
ROOF_SLAB_T = 0.18
Z_RIDGE_TOP = 13.32
Z_RIDGE_BOT = Z_RIDGE_TOP - ROOF_SLAB_T / ROOF_COS

BAY_PITCH = 2.32
SIDE_PITCH = 2.85

WIN_GLASS_W = 1.22
WIN_GLASS_H = 1.82
WIN_JAMB_W = 0.18

PIPE_X = 8.34
QUOIN_LONG = 0.80
QUOIN_SHORT = 0.48
QUOIN_PROTRUDE = 0.08


def roof_top_z(y):
    return Z_RIDGE_TOP - abs(y) * ROOF_TAN


def roof_bot_z(y):
    return Z_RIDGE_BOT - abs(y) * ROOF_TAN


def octagon_v(x, y, z, diam, h, m):
    t = diam * (math.sqrt(2.0) - 1.0)
    box(x, y, z, diam, t, h, m, 0, 0, 0)
    box(x, y, z, diam, t, h, m, 0, 0, 45)
    box(x, y, z, diam, t, h, m, 0, 0, 90)
    box(x, y, z, diam, t, h, m, 0, 0, 135)


def finial_ball(x, y, z, diam, m):
    s = diam * 0.78
    p = diam * 0.56
    box(x, y, z, s, s, s, m)
    box(x, y, z, diam, p, p, m)
    box(x, y, z, p, diam, p, m)
    box(x, y, z, p, p, diam, m)


def build_base_and_walls():
    # Stone plinth wrapping all four sides
    box(0.0, 0.0, PLINTH_H * 0.5, W + 0.22, D + 0.22, PLINTH_H, 'stone')
    # Subtle plinth cap step on front, left, and right
    box(0.0, -HD - 0.115, PLINTH_H - 0.04, W + 0.26, 0.07, 0.08, 'stone')
    box(-HW - 0.115, 0.0, PLINTH_H - 0.04, 0.07, D + 0.26, 0.08, 'stone')
    box(HW + 0.115, 0.0, PLINTH_H - 0.04, 0.07, D + 0.26, 0.08, 'stone')

    # Main solid brick wall core
    wall_h = Z_WALL_TOP - PLINTH_H
    box(0.0, 0.0, PLINTH_H + wall_h * 0.5, W, D, wall_h, 'brick')

    # Continuous two-tier ivory string courses between floors (all 4 sides for clean corner wrap)
    for zb in (Z_B1, Z_B2):
        # Lower narrower tier
        box(0.0, 0.0, zb + 0.06, W + 0.24, D + 0.24, 0.12, 'ivory')
        # Upper projecting tier
        box(0.0, 0.0, zb + 0.18, W + 0.36, D + 0.36, 0.12, 'ivory')

    # Three-tier main eaves cornice wrapping front, rear, and gable bases
    box(0.0, 0.0, Z_EAVES + 0.05, W + 0.24, D + 0.24, 0.10, 'ivory')
    box(0.0, 0.0, Z_EAVES + 0.16, W + 0.44, D + 0.44, 0.12, 'ivory')
    box(0.0, 0.0, Z_EAVES + 0.27, W + 0.68, D + 0.68, 0.10, 'ivory')

    # Gable triangle brick infill at both ends (-X and +X)
    n_slices = 36
    z0 = Z_WALL_TOP - 0.02
    z1 = Z_RIDGE_BOT + 0.01
    sh = (z1 - z0) / n_slices
    for sx in (-1.0, 1.0):
        cx = sx * (HW - 0.09)
        for i in range(n_slices):
            sz_bot = z0 + i * sh
            sz_top = sz_bot + sh
            sz = 0.5 * (sz_bot + sz_top)
            half_y = (Z_RIDGE_BOT - sz_top) / ROOF_TAN
            if half_y > 0.02:
                box(cx, 0.0, sz, 0.18, 2.0 * half_y, sh + 0.012, 'brick')


def build_quoins():
    # Five alternating courses per floor at all four corners
    floors = (Z_F1, Z_F2, Z_F3)
    gap = 0.05
    n_courses = 5
    qh = (FLOOR_CLEAR_H - gap * (n_courses - 1)) / n_courses
    for z_start in floors:
        for c in range(n_courses):
            zc = z_start + c * (qh + gap) + qh * 0.5
            if c % 2 == 0:
                lx = QUOIN_LONG
                ly = QUOIN_SHORT
            else:
                lx = QUOIN_SHORT
                ly = QUOIN_LONG
            for sx in (-1.0, 1.0):
                for sy in (-1.0, 1.0):
                    # X-running leg flush around corner on front/rear face
                    cx_x = sx * (HW + QUOIN_PROTRUDE - lx * 0.5)
                    cy_x = sy * (HD - 0.06 + (QUOIN_PROTRUDE + 0.06) * 0.5)
                    box(cx_x, cy_x, zc, lx, QUOIN_PROTRUDE + 0.06, qh, 'ivory')
                    # Y-running leg flush around corner on side face
                    cx_y = sx * (HW - 0.06 + (QUOIN_PROTRUDE + 0.06) * 0.5)
                    cy_y = sy * (HD + QUOIN_PROTRUDE - ly * 0.5)
                    box(cx_y, cy_y, zc, QUOIN_PROTRUDE + 0.06, ly, qh, 'ivory')


def build_roof():
    span_x = W + 2.0 * ROOF_OH_X
    half_y = HD + ROOF_OH_Y
    slope_len = half_y / ROOF_COS
    mid_y_mag = half_y * 0.5
    mid_z_top = Z_RIDGE_TOP - mid_y_mag * ROOF_TAN

    # Front (-Y, rx = +ROOF_DEG) and Rear (+Y, rx = -ROOF_DEG) slate roof decks
    for sy in (-1.0, 1.0):
        rx = -sy * ROOF_DEG
        ny = sy * ROOF_SIN
        nz = ROOF_COS
        # Deck centered half thickness below top plane
        cy = sy * mid_y_mag - ny * (ROOF_SLAB_T * 0.5)
        cz = mid_z_top - nz * (ROOF_SLAB_T * 0.5)
        box(0.0, cy, cz, span_x, slope_len, ROOF_SLAB_T, 'slate', rx, 0, 0)

        # Raised standing-seam slate ribs evenly spaced along X
        rib_w = 0.055
        rib_h = 0.075
        ry_c = sy * mid_y_mag + ny * (rib_h * 0.45)
        rz_c = mid_z_top + nz * (rib_h * 0.45)
        rib_step = (span_x - 0.12) / 30.0
        for i in range(-14, 15):
            rx_pos = i * rib_step
            box(rx_pos, ry_c, rz_c, rib_w, slope_len - 0.04, rib_h, 'slate', rx, 0, 0)

        # Copper rake edge flashing at both gable ends
        flash_w = 0.11
        flash_h = 0.15
        fy_c = sy * mid_y_mag - ny * 0.015
        fz_c = mid_z_top - nz * 0.015
        for sx in (-1.0, 1.0):
            box(sx * (HW + ROOF_OH_X - 0.02), fy_c, fz_c, flash_w, slope_len + 0.08, flash_h, 'copper', rx, 0, 0)

            # Two-tier ivory raking pediment cornice beneath gable overhang
            by1 = sy * (mid_y_mag - 0.04) - ny * (ROOF_SLAB_T + 0.10)
            bz1 = mid_z_top + 0.04 * ROOF_TAN - nz * (ROOF_SLAB_T + 0.10)
            box(sx * (HW + ROOF_OH_X * 0.52), by1, bz1, ROOF_OH_X + 0.04, slope_len + 0.06, 0.22, 'ivory', rx, 0, 0)

            by2 = sy * (mid_y_mag - 0.10) - ny * (ROOF_SLAB_T + 0.27)
            bz2 = mid_z_top + 0.10 * ROOF_TAN - nz * (ROOF_SLAB_T + 0.27)
            box(sx * (HW + ROOF_OH_X * 0.32), by2, bz2, ROOF_OH_X * 0.72, slope_len - 0.08, 0.14, 'ivory', rx, 0, 0)

        # Copper eaves gutter along full front and rear roof edges
        gy = sy * (half_y + 0.05)
        gz = Z_RIDGE_TOP - half_y * ROOF_TAN - 0.08
        box(0.0, gy, gz, span_x + 0.12, 0.16, 0.16, 'copper')
        # Subtle gutter lip rim
        box(0.0, gy + sy * 0.06, gz + 0.06, span_x + 0.14, 0.06, 0.06, 'copper')
        # Small end caps / fascia strip behind gutter
        box(0.0, sy * (half_y - 0.04), gz - 0.04, span_x + 0.04, 0.08, 0.14, 'copper')

    # Copper ridge cap (two sloped wings + rounded crest roll)
    ridge_len = span_x + 0.14
    for sy in (-1.0, 1.0):
        rx = -sy * ROOF_DEG
        box(0.0, sy * 0.11, Z_RIDGE_TOP + 0.02, ridge_len, 0.28, 0.07, 'copper', rx, 0, 0)
    box(0.0, 0.0, Z_RIDGE_TOP + 0.08, ridge_len + 0.02, 0.15, 0.09, 'copper')
    # Small ridge apex diamond filler on gable ends
    for sx in (-1.0, 1.0):
        box(sx * (HW + ROOF_OH_X * 0.48), 0.0, Z_RIDGE_TOP - 0.12, ROOF_OH_X + 0.04, 0.34, 0.26, 'ivory')


def build_chimneys():
    # Two symmetrical chimneys on the rear roof slope just behind the ridge
    cy = 1.18
    for sx in (-1.0, 1.0):
        cx = sx * 5.80
        # Flashing collar angled cleanly to rear roof
        fy = cy
        fz = roof_top_z(fy) + 0.02
        box(cx, fy, fz, 1.42, 1.24, 0.14, 'slate', -ROOF_DEG, 0, 0)

        # Brick shaft starting safely inside attic up to cap
        z_bot = 11.95
        z_top = 14.55
        sh = z_top - z_bot
        box(cx, cy, z_bot + sh * 0.5, 1.28, 1.02, sh, 'brick')

        # Subtle brick upper necking strip
        box(cx, cy, z_top - 0.10, 1.34, 1.08, 0.08, 'brick')

        # Two-tier overhanging slate crown cap
        box(cx, cy, z_top + 0.06, 1.44, 1.18, 0.12, 'slate')
        box(cx, cy, z_top + 0.195, 1.60, 1.34, 0.15, 'slate')

        # Four dark iron octagonal chimney pots in a 2x2 cluster
        z_cap_top = z_top + 0.27
        pot_h = 0.56
        for dx in (-0.32, 0.32):
            for dy in (-0.23, 0.23):
                px = cx + dx
                py = cy + dy
                octagon_v(px, py, z_cap_top + 0.04, 0.32, 0.08, 'iron')
                octagon_v(px, py, z_cap_top + pot_h * 0.5, 0.27, pot_h, 'iron')
                octagon_v(px, py, z_cap_top + pot_h - 0.045, 0.32, 0.09, 'iron')


def build_dormer(cx):
    y_front = -4.60
    y_roof_front = -4.98
    z_eaves = 11.98
    half_body = 0.80
    roof_oh = 0.17
    d_deg = 32.0
    d_rad = math.radians(d_deg)
    d_sin = math.sin(d_rad)
    d_cos = math.cos(d_rad)
    d_tan = math.tan(d_rad)

    z_base = roof_top_z(y_front) - 0.06
    body_h = z_eaves - z_base

    # Brick backing core behind dormer window
    box(cx, y_front + 0.25, z_base + body_h * 0.5, half_body * 2.0 - 0.06, 0.50, body_h, 'brick')

    # Brick side cheeks cut cleanly along main roof slope
    n_cheek = 18
    ch_h = body_h / n_cheek
    for i in range(n_cheek):
        sz_bot = z_base + i * ch_h
        sz_top = sz_bot + ch_h
        sz = 0.5 * (sz_bot + sz_top)
        y_hit = (sz_top - Z_RIDGE_TOP) / ROOF_TAN + 0.14
        if y_hit > y_front + 0.04:
            cd = y_hit - y_front
            cy_c = 0.5 * (y_front + y_hit)
            for s in (-1.0, 1.0):
                box(cx + s * (half_body - 0.09), cy_c, sz, 0.18, cd, ch_h + 0.01, 'brick')

    # Dormer front ivory window surround & 4-pane square-ish window
    win_w = 1.06
    z_sill_bot = 10.46
    z_sill_top = 10.60
    z_glass_bot = 10.60
    z_glass_top = 11.74
    win_h = z_glass_top - z_glass_bot
    z_glass_c = 0.5 * (z_glass_bot + z_glass_top)

    # Side ivory pilasters/jambs
    pil_w = (half_body * 2.0 - win_w) * 0.5
    for s in (-1.0, 1.0):
        box(cx + s * (win_w * 0.5 + pil_w * 0.5), y_front - 0.055, 0.5 * (z_base + z_eaves), pil_w, 0.13, body_h + 0.02, 'ivory')
        # Slight outer corner edge accent
        box(cx + s * (half_body - 0.05), y_front - 0.08, 0.5 * (z_base + z_eaves), 0.10, 0.08, body_h, 'ivory')

    # Bottom projecting sill and apron
    box(cx, y_front - 0.10, 0.5 * (z_sill_bot + z_sill_top), half_body * 2.0 + 0.14, 0.22, 0.14, 'ivory')
    box(cx, y_front - 0.04, z_sill_bot - 0.04, half_body * 2.0, 0.10, 0.10, 'ivory')

    # Top lintel / entablature under pediment
    box(cx, y_front - 0.085, 0.5 * (z_glass_top + z_eaves), half_body * 2.0 + 0.18, 0.18, z_eaves - z_glass_top, 'ivory')
    box(cx, y_front - 0.125, z_eaves - 0.035, half_body * 2.0 + 0.28, 0.26, 0.07, 'ivory')

    # Dark recessed glass pane
    box(cx, y_front - 0.015, z_glass_c, win_w + 0.02, 0.06, win_h + 0.02, 'glass')

    # Thin inner ivory window sash frame + 4-pane cross mullions
    for s in (-1.0, 1.0):
        box(cx + s * (win_w * 0.5 - 0.03), y_front - 0.06, z_glass_c, 0.06, 0.06, win_h, 'ivory')
        box(cx, y_front - 0.06, z_glass_c + s * (win_h * 0.5 - 0.03), win_w, 0.06, 0.06, 'ivory')
    box(cx, y_front - 0.062, z_glass_c, 0.07, 0.06, win_h, 'ivory')
    box(cx, y_front - 0.062, z_glass_c + 0.03, win_w, 0.06, 0.07, 'ivory')

    # Triangular ivory pediment tympanum and sloped raking cornices
    ped_half = half_body + roof_oh
    z_ped_top = z_eaves + ped_half * d_tan
    z_ridge_top = z_ped_top + 0.10
    n_ped = 11
    ph = (z_ped_top - z_eaves) / n_ped
    for i in range(n_ped):
        pz_bot = z_eaves + i * ph
        pz_top = pz_bot + ph
        pz = 0.5 * (pz_bot + pz_top)
        hw_p = (z_ped_top - pz_top) / d_tan
        if hw_p > 0.02:
            box(cx, y_front - 0.055, pz, hw_p * 2.0, 0.12, ph + 0.01, 'ivory')

    # Fill behind pediment triangle so side angles show no gap under copper roof
    for i in range(n_ped):
        pz_bot = z_eaves + i * ph
        pz_top = pz_bot + ph
        pz = 0.5 * (pz_bot + pz_top)
        hw_p = max(0.0, (z_ped_top - pz_top) / d_tan - 0.08)
        y_hit = (pz_top - Z_RIDGE_TOP) / ROOF_TAN + 0.16
        if hw_p > 0.03 and y_hit > y_front + 0.02:
            box(cx, 0.5 * (y_front + y_hit), pz, hw_p * 2.0, y_hit - y_front, ph + 0.01, 'brick')

    # Sloped ivory pediment bargeboards framing the tympanum
    rake_len = (ped_half + 0.04) / d_cos
    for s in (-1.0, 1.0):
        rx_c = cx + s * (ped_half * 0.5)
        rz_c = 0.5 * (z_eaves + z_ped_top) - 0.04
        box(rx_c, y_front - 0.135, rz_c, rake_len, 0.24, 0.12, 'ivory', 0, s * d_deg, 0)

    # Dormer pitched copper roof slopes cut cleanly into main slate roof plane
    n_strips = 12
    strip_dx = ped_half / n_strips
    strip_w = strip_dx / d_cos + 0.014
    roof_t = 0.10
    for s in (-1.0, 1.0):
        for i in range(n_strips):
            dx = (i + 0.5) * strip_dx
            sx_c = cx + s * dx
            z_st = z_ridge_top - dx * d_tan
            y_hit = (z_st - 0.06 - Z_RIDGE_TOP) / ROOF_TAN + 0.18
            if y_hit > y_roof_front + 0.05:
                rd = y_hit - y_roof_front
                ry_c = 0.5 * (y_roof_front + y_hit)
                rz_c = z_st - (roof_t * 0.5) * d_cos
                box(sx_c, ry_c, rz_c, strip_w, rd, roof_t, 'copper', 0, s * d_deg, 0)

    # Copper dormer ridge roll
    y_ridge_hit = (z_ridge_top - 0.04 - Z_RIDGE_TOP) / ROOF_TAN + 0.14
    box(cx, 0.5 * (y_roof_front - 0.02 + y_ridge_hit), z_ridge_top + 0.02, 0.14, y_ridge_hit - y_roof_front + 0.02, 0.09, 'copper')


def build_window_local(cx, cy, z_floor, nx, ny):
    # nx, ny is outward unit normal: front=(0,-1), left=(-1,0), right=(1,0)
    # tx, ty is horizontal tangent along the wall
    tx = -ny
    ty = nx

    def wbox(ut, un, z, wt, wn, h, m):
        x = cx + tx * ut + nx * un
        y = cy + ty * ut + ny * un
        if abs(nx) > 0.5:
            box(x, y, z, wn, wt, h, m)
        else:
            box(x, y, z, wt, wn, h, m)

    gw = WIN_GLASS_W
    gh = WIN_GLASS_H
    jw = WIN_JAMB_W
    fw = gw + 2.0 * jw

    z_sill_bot = z_floor + 0.36
    z_sill_top = z_floor + 0.48
    z_g_bot = z_sill_top
    z_g_top = z_g_bot + gh
    z_g_c = 0.5 * (z_g_bot + z_g_top)
    z_lint_top = z_g_top + 0.16
    z_cap_top = z_lint_top + 0.12

    # Dark blue recessed glass
    wbox(0.0, 0.02, z_g_c, gw + 0.04, 0.06, gh + 0.04, 'glass')

    # Thin inner ivory window sash frame
    sash_t = 0.055
    for s in (-1.0, 1.0):
        wbox(s * (gw * 0.5 - sash_t * 0.5), 0.065, z_g_c, sash_t, 0.05, gh, 'ivory')
        wbox(0.0, 0.065, z_g_c + s * (gh * 0.5 - sash_t * 0.5), gw, 0.05, sash_t, 'ivory')

    # Four-pane cross mullions (horizontal bar offset slightly above mid-height)
    wbox(0.0, 0.068, z_g_c, 0.072, 0.052, gh, 'ivory')
    z_transom = z_g_bot + gh * 0.57
    wbox(0.0, 0.068, z_transom, gw, 0.052, 0.072, 'ivory')

    # Outer chunky ivory side jamb casings
    for s in (-1.0, 1.0):
        wbox(s * (gw * 0.5 + jw * 0.5), 0.065, z_g_c, jw, 0.14, gh + 0.02, 'ivory')

    # Projecting window sill, apron strip, and two support corbel ears
    wbox(0.0, 0.105, 0.5 * (z_sill_bot + z_sill_top), fw + 0.16, 0.23, 0.12, 'ivory')
    wbox(0.0, 0.055, z_sill_bot - 0.045, fw - 0.06, 0.12, 0.09, 'ivory')
    for s in (-1.0, 1.0):
        wbox(s * (gw * 0.5 + 0.06), 0.085, z_sill_bot - 0.085, 0.16, 0.17, 0.17, 'ivory')

    # Upper lintel fascia, projecting hood cap, and central keystone accent
    wbox(0.0, 0.075, 0.5 * (z_g_top + z_lint_top), fw + 0.04, 0.16, 0.16, 'ivory')
    wbox(0.0, 0.105, 0.5 * (z_lint_top + z_cap_top), fw + 0.20, 0.23, 0.12, 'ivory')
    wbox(0.0, 0.12, 0.5 * (z_g_top + z_cap_top) + 0.02, 0.24, 0.24, 0.30, 'ivory')


def build_all_windows():
    floors = (Z_F1, Z_F2, Z_F3)
    # Front facade: 7 bays (Floor 1 center bay is the main entrance door)
    for fi, zf in enumerate(floors):
        for bi in range(-3, 4):
            if fi == 0 and bi == 0:
                continue
            bx = bi * BAY_PITCH
            build_window_local(bx, -HD, zf, 0.0, -1.0)

    # Left (-X) and Right (+X) gable facades: 3 bays x 3 floors
    for sx in (-1.0, 1.0):
        for zf in floors:
            for bi in (-1, 0, 1):
                by = bi * SIDE_PITCH
                build_window_local(sx * HW, by, zf, sx, 0.0)


def build_gable_diamonds():
    zc = Z_WALL_TOP + 1.44
    outer = 1.24
    bar_w = 0.17
    inner = outer - bar_w * 2.0
    step = (outer - bar_w) * 0.5

    for sx in (-1.0, 1.0):
        cx = sx * HW
        # Dark blue diamond glass (square rotated 45 deg about X)
        box(cx + sx * 0.02, 0.0, zc, 0.06, inner + 0.06, inner + 0.06, 'glass', 45, 0, 0)

        # Outer 4-bar ivory diamond frame (using 2 pairs rotated 45 deg about X)
        for sd in (-1.0, 1.0):
            # Offset perpendicular to each diagonal side
            dy_a = sd * step / math.sqrt(2.0)
            dz_a = sd * step / math.sqrt(2.0)
            box(cx + sx * 0.075, dy_a, zc + dz_a, 0.16, outer, bar_w, 'ivory', 45, 0, 0)
            box(cx + sx * 0.075, -dy_a, zc + dz_a, 0.16, bar_w, outer, 'ivory', 45, 0, 0)

        # Vertical and horizontal (+) cross mullions inside the diamond
        box(cx + sx * 0.065, 0.0, zc, 0.06, 0.075, inner + 0.08, 'ivory', 0, 0, 0)
        box(cx + sx * 0.065, 0.0, zc, 0.06, inner + 0.08, 0.075, 'ivory', 0, 0, 0)


def build_entrance():
    y_w = -HD
    # Three stone steps leading up to plinth/threshold height (0.66m = 3 x 0.22m)
    step_w = 2.66
    step_h = PLINTH_H / 3.0
    for i in range(3):
        zt = (i + 1) * step_h
        front_y = y_w - 1.38 + i * 0.34
        depth_s = y_w - front_y + 0.06
        box(0.0, 0.5 * (y_w + 0.06 + front_y), zt * 0.5, step_w, depth_s, zt, 'stone')
        # Crisp projecting tread nosing lip
        box(0.0, front_y - 0.015, zt - 0.03, step_w + 0.06, 0.08, 0.06, 'stone')

    # Stone threshold strip
    box(0.0, y_w - 0.12, PLINTH_H + 0.03, 1.92, 0.26, 0.06, 'stone')

    # Ivory outer door surround pilasters and header bar
    door_outer_w = 1.88
    door_inner_w = 1.48
    pil_w = (door_outer_w - door_inner_w) * 0.5
    z_door_bot = PLINTH_H
    z_door_top = 2.34
    z_transom_bot = 2.42
    z_transom_top = 2.86

    for s in (-1.0, 1.0):
        px = s * (door_inner_w * 0.5 + pil_w * 0.5)
        box(px, y_w - 0.065, 0.5 * (z_door_bot + z_transom_top + 0.12), pil_w, 0.15, z_transom_top + 0.12 - z_door_bot, 'ivory')
        # Pilaster base plinth block
        box(px, y_w - 0.09, z_door_bot + 0.12, pil_w + 0.06, 0.19, 0.24, 'ivory')

    # Transom horizontal bar separating wood doors and upper glass fanlight
    box(0.0, y_w - 0.06, 0.5 * (z_door_top + z_transom_bot), door_outer_w, 0.13, z_transom_bot - z_door_top, 'ivory')
    box(0.0, y_w - 0.07, z_transom_top + 0.06, door_outer_w + 0.10, 0.16, 0.12, 'ivory')

    # Double wood door leaves with subtle raised panels and gold handles
    leaf_w = (door_inner_w - 0.03) * 0.5
    leaf_h = z_door_top - z_door_bot
    leaf_zc = 0.5 * (z_door_bot + z_door_top)
    for s in (-1.0, 1.0):
        lx = s * (leaf_w * 0.5 + 0.015)
        box(lx, y_w - 0.03, leaf_zc, leaf_w, 0.08, leaf_h, 'wood')
        # Upper and lower subtle raised panel stiles
        box(lx, y_w - 0.068, z_door_bot + leaf_h * 0.72, leaf_w - 0.18, 0.03, leaf_h * 0.34, 'wood')
        box(lx, y_w - 0.068, z_door_bot + leaf_h * 0.28, leaf_w - 0.18, 0.03, leaf_h * 0.34, 'wood')
        # Gold door knob / handle
        box(s * 0.11, y_w - 0.105, z_door_bot + 0.90, 0.06, 0.07, 0.06, 'gold')
        box(s * 0.11, y_w - 0.085, z_door_bot + 0.90, 0.08, 0.03, 0.16, 'gold')

    # Center vertical shadow gap strip
    box(0.0, y_w - 0.04, leaf_zc, 0.03, 0.065, leaf_h, 'iron')

    # Dark blue glass transom window above doors with ivory center mullion
    box(0.0, y_w - 0.02, 0.5 * (z_transom_bot + z_transom_top), door_inner_w + 0.02, 0.06, z_transom_top - z_transom_bot + 0.02, 'glass')
    box(0.0, y_w - 0.055, 0.5 * (z_transom_bot + z_transom_top), 0.065, 0.055, z_transom_top - z_transom_bot, 'ivory')

    # Striped red & ivory awning (11 stripes: 6 red, 5 ivory)
    awn_w = 2.42
    n_stripes = 11
    st_w = awn_w / n_stripes
    y_back = y_w + 0.02
    y_front = y_w - 1.12
    z_back = 3.42
    z_front = 2.94
    dy_a = y_back - y_front
    dz_a = z_back - z_front
    awn_len = math.sqrt(dy_a * dy_a + dz_a * dz_a)
    awn_deg = math.degrees(math.atan2(dz_a, dy_a))
    val_h = 0.24
    val_z = z_front - val_h * 0.5

    for i in range(n_stripes):
        sx_c = -awn_w * 0.5 + (i + 0.5) * st_w
        mat = 'red' if i % 2 == 0 else 'ivory'
        # Sloped canopy stripe
        box(sx_c, 0.5 * (y_back + y_front), 0.5 * (z_back + z_front), st_w + 0.002, awn_len, 0.06, mat, awn_deg, 0, 0)
        # Vertical front valance stripe
        box(sx_c, y_front + 0.025, val_z, st_w + 0.002, 0.055, val_h, mat)

    # Solid red triangular side cheeks and thin iron side support arms
    n_ck = 9
    ck_h = dz_a / n_ck
    for s in (-1.0, 1.0):
        ex = s * (awn_w * 0.5 - 0.022)
        for j in range(n_ck):
            cz_b = z_front + j * ck_h
            cz_t = cz_b + ck_h
            y_start = y_front + (cz_t - z_front) * (dy_a / dz_a)
            if y_back > y_start + 0.02:
                box(ex, 0.5 * (y_start + y_back), 0.5 * (cz_b + cz_t), 0.044, y_back - y_start, ck_h + 0.008, 'red')
        # Thin iron support bar under side of awning
        box(s * (awn_w * 0.5 - 0.08), 0.5 * (y_front + 0.14 + y_back), z_front - 0.06, 0.04, dy_a - 0.12, 0.04, 'iron')
        box(s * (awn_w * 0.5 - 0.08), y_w - 0.34, z_front - 0.24, 0.04, 0.72, 0.04, 'iron', 28, 0, 0)

    # Flanking warm gold wall lanterns with dark iron frames & brackets
    for s in (-1.0, 1.0):
        lx = s * 1.18
        ly = y_w - 0.20
        lz = 2.18
        # Wall backplate and bracket arm
        box(lx, y_w - 0.03, lz + 0.02, 0.12, 0.06, 0.34, 'iron')
        box(lx, y_w - 0.12, lz + 0.12, 0.05, 0.18, 0.05, 'iron')
        # Warm glowing lantern core
        box(lx, ly, lz, 0.19, 0.19, 0.32, 'gold')
        # Bottom cap and finial drop
        box(lx, ly, lz - 0.175, 0.22, 0.22, 0.04, 'iron')
        box(lx, ly, lz - 0.22, 0.10, 0.10, 0.06, 'iron')
        # Top stepped roof cap and finial
        box(lx, ly, lz + 0.175, 0.24, 0.24, 0.04, 'iron')
        box(lx, ly, lz + 0.215, 0.15, 0.15, 0.05, 'iron')
        box(lx, ly, lz + 0.26, 0.07, 0.07, 0.05, 'iron')


def build_balcony(cx, width, z_floor):
    y_w = -HD
    proj = 0.88
    y_front = y_w - proj
    deck_t = 0.11
    z_deck_top = z_floor + 0.38
    z_deck_c = z_deck_top - deck_t * 0.5
    z_deck_bot = z_deck_top - deck_t

    # Iron balcony deck slab and subtle front edge fascia trim
    box(cx, 0.5 * (y_w + y_front), z_deck_c, width, proj, deck_t, 'iron')
    box(cx, y_front + 0.025, z_deck_bot - 0.025, width + 0.02, 0.05, 0.05, 'iron')

    # Diagonal iron brackets extending downward across the string course to the brick wall
    br_drop = 0.72
    br_dy = proj - 0.10
    br_len = math.sqrt(br_dy * br_dy + br_drop * br_drop)
    br_deg = math.degrees(math.atan2(br_drop, br_dy))
    br_offsets = (-width * 0.41, 0.0, width * 0.41)
    for dx in br_offsets:
        bx = cx + dx
        # Angled brace strut (high at -Y front, low at +Y wall)
        box(bx, y_w - br_dy * 0.5, z_deck_bot - br_drop * 0.5, 0.065, br_len, 0.065, 'iron', -br_deg, 0, 0)
        # Wall mounting plate
        box(bx, y_w - 0.03, z_deck_bot - br_drop * 0.5, 0.10, 0.06, br_drop + 0.08, 'iron')
        # Horizontal under-deck rail
        box(bx, y_w - br_dy * 0.5, z_deck_bot - 0.03, 0.07, br_dy, 0.06, 'iron')

    # Railing corner posts, gold ball finials, horizontal rails, and vertical balusters
    rail_h = 0.88
    z_bot_rail = z_deck_top + 0.09
    z_sub_rail = z_deck_top + rail_h - 0.10
    z_top_rail = z_deck_top + rail_h
    p_front_y = y_front + 0.04
    left_x = cx - width * 0.5 + 0.04
    right_x = cx + width * 0.5 - 0.04

    # Front corner newel posts with gold finial spheres and collar rings
    for px in (left_x, right_x):
        box(px, p_front_y, z_deck_top + (rail_h + 0.06) * 0.5, 0.075, 0.075, rail_h + 0.06, 'iron')
        box(px, p_front_y, z_top_rail + 0.06, 0.095, 0.095, 0.035, 'gold')
        finial_ball(px, p_front_y, z_top_rail + 0.13, 0.115, 'gold')

    # Front horizontal rails (bottom, decorative upper sub-rail, top handrail)
    front_span = right_x - left_x
    box(cx, p_front_y, z_bot_rail, front_span, 0.045, 0.04, 'iron')
    box(cx, p_front_y, z_sub_rail, front_span, 0.042, 0.035, 'iron')
    box(cx, p_front_y, z_top_rail, front_span + 0.04, 0.065, 0.05, 'iron')

    # Side return horizontal rails back to the front wall
    side_span = y_w - p_front_y
    side_cy = 0.5 * (y_w + p_front_y)
    for px in (left_x, right_x):
        box(px, side_cy, z_bot_rail, 0.045, side_span, 0.04, 'iron')
        box(px, side_cy, z_sub_rail, 0.042, side_span, 0.035, 'iron')
        box(px, side_cy, z_top_rail, 0.065, side_span, 0.05, 'iron')

    # Closely spaced vertical iron pickets along front railing
    n_front = int(round(front_span / 0.145))
    pf_step = front_span / n_front
    picket_h = rail_h - 0.08
    picket_zc = z_deck_top + 0.08 + picket_h * 0.5
    for i in range(1, n_front):
        px = left_x + i * pf_step
        box(px, p_front_y, picket_zc, 0.028, 0.028, picket_h, 'iron')

    # Vertical iron pickets along both side returns
    n_side = int(round(side_span / 0.15))
    ps_step = side_span / n_side
    for px in (left_x, right_x):
        for i in range(1, n_side):
            py = p_front_y + i * ps_step
            box(px, py, picket_zc, 0.028, 0.028, picket_h, 'iron')


def build_balconies():
    # Floor 2 left balcony (spanning bays 1 and 2)
    build_balcony(-5.78, 4.20, Z_F2)
    # Floor 2 right balcony (spanning bays 6 and 7)
    build_balcony(5.78, 4.20, Z_F2)
    # Floor 3 center balcony (centered over bay 4, overlapping inner halves of bays 3 and 5)
    build_balcony(0.0, 5.00, Z_F3)


def build_downspouts():
    # Four oxidized copper rainwater downspouts near front and rear corners
    y_off = HD + 0.19
    pipe_bot = 0.24
    pipe_top = 9.72
    pipe_h = pipe_top - pipe_bot
    pipe_zc = 0.5 * (pipe_bot + pipe_top)
    strap_zs = (1.30, 3.05, 4.45, 6.20, 7.60, 9.10)

    for sx in (-1.0, 1.0):
        px = sx * PIPE_X
        for sy in (-1.0, 1.0):
            py = sy * y_off
            # Vertical octagonal copper downspout
            octagon_v(px, py, pipe_zc, 0.13, pipe_h, 'copper')

            # Copper rainwater hopper head just under eaves gutter
            box(px, py + sy * 0.03, 9.68, 0.30, 0.22, 0.26, 'copper')
            box(px, py + sy * 0.04, 9.81, 0.36, 0.26, 0.07, 'copper')
            # Short elbow offset connecting gutter back to hopper head
            box(px, sy * (HD + 0.32), 9.78, 0.16, 0.28, 0.12, 'copper')

            # Wall mounting clamp straps
            for sz in strap_zs:
                box(px, py - sy * 0.05, sz, 0.19, 0.16, 0.07, 'copper')

            # Angled bottom drain shoe directing water outward
            box(px, py + sy * 0.06, 0.17, 0.13, 0.24, 0.12, 'copper', sy * 30.0, 0, 0)
            box(px, py + sy * 0.13, 0.10, 0.15, 0.10, 0.12, 'copper')


build_base_and_walls()
build_quoins()
build_roof()
build_chimneys()
for dormer_x in (-2.0 * BAY_PITCH, 0.0, 2.0 * BAY_PITCH):
    build_dormer(dormer_x)
build_all_windows()
build_gable_diamonds()
build_entrance()
build_balconies()
build_downspouts()

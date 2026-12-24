# Procedural reconstruction of arcade.png (arc06)
# Main wall block: 18 x 10 m centered at X=Y=0, front faces -Y, Z up, ground 0.

WALL_W = 18.0
WALL_D = 10.0
HX = WALL_W * 0.5
HY = WALL_D * 0.5

PLINTH_H = 0.60
BAND1_BOT = 3.82
BAND1_TOP = 4.08
BAND2_BOT = 7.04
BAND2_TOP = 7.30
CORNICE_BOT = 10.26

Z_EAVE_WALL = 10.82
ROOF_RISE = 3.10
Z_RIDGE = Z_EAVE_WALL + ROOF_RISE
ROOF_SLOPE = ROOF_RISE / HY
ROOF_THETA = math.atan(ROOF_SLOPE)
ROOF_DEG = math.degrees(ROOF_THETA)
ROOF_COS = math.cos(ROOF_THETA)
ROOF_SIN = math.sin(ROOF_THETA)
ROOF_OH_X = 0.46
ROOF_OH_Y = 0.50
ROOF_T = 0.16

BAY_PX = 2.35
BAY_XS = [-3.0 * BAY_PX, -2.0 * BAY_PX, -1.0 * BAY_PX, 0.0, 1.0 * BAY_PX, 2.0 * BAY_PX, 3.0 * BAY_PX]
BAY_PY = 2.75
BAY_YS = [-BAY_PY, 0.0, BAY_PY]
DORMER_XS = [-2.0 * BAY_PX, 0.0, 2.0 * BAY_PX]

WIN_GW = 1.18
WIN_GH = 1.88
WIN_JAMB = 0.16
WIN_OW = WIN_GW + 2.0 * WIN_JAMB
WIN_TRANSOM_H = 0.09
WIN_LOWER_H = 1.14


def span_box(x0, x1, y0, y1, z0, z1, m, rx=0.0, ry=0.0, rz=0.0):
    box(
        (x0 + x1) * 0.5,
        (y0 + y1) * 0.5,
        (z0 + z1) * 0.5,
        abs(x1 - x0),
        abs(y1 - y0),
        abs(z1 - z0),
        m,
        rx,
        ry,
        rz,
    )


def build_core_and_trim():
    # Base plinth
    span_box(-HX - 0.10, HX + 0.10, -HY - 0.10, HY + 0.10, 0.0, PLINTH_H, "stone")

    # Main brick wall block (18 x 10 m, rear wall plain)
    span_box(-HX, HX, -HY, HY, PLINTH_H, 10.62, "brick")

    # String courses (2-step classical bands wrapping all four sides)
    for z0, z1 in ((BAND1_BOT, BAND1_TOP), (BAND2_BOT, BAND2_TOP)):
        zm = z0 + 0.12
        span_box(-HX - 0.11, HX + 0.11, -HY - 0.11, HY + 0.11, z0, zm, "ivory")
        span_box(-HX - 0.15, HX + 0.15, -HY - 0.15, HY + 0.15, zm, z1, "ivory")

    # Main stepped eave cornice (kept strictly clear of roof underside)
    span_box(-HX - 0.13, HX + 0.13, -HY - 0.13, HY + 0.13, CORNICE_BOT, CORNICE_BOT + 0.10, "ivory")
    span_box(-HX - 0.21, HX + 0.21, -HY - 0.21, HY + 0.21, CORNICE_BOT + 0.10, CORNICE_BOT + 0.20, "ivory")
    # Horizontal gable pediment cornice base (X gables only, clears sloped roof)
    span_box(-HX - 0.30, HX + 0.30, -HY - 0.10, HY + 0.10, CORNICE_BOT + 0.20, CORNICE_BOT + 0.32, "ivory")

    # Eave fascia boards behind front and rear gutters
    fascia_w = WALL_W + 2.0 * (ROOF_OH_X - 0.06)
    for sy in (-1.0, 1.0):
        yf = sy * (HY + ROOF_OH_Y - 0.07)
        box(0.0, yf, 10.30, fascia_w, 0.08, 0.16, "ivory")


def build_quoins():
    # 5 alternating ivory quoin stones per floor at all 4 corners
    floors = (
        (PLINTH_H + 0.06, BAND1_BOT - 0.06),
        (BAND1_TOP + 0.05, BAND2_BOT - 0.05),
        (BAND2_TOP + 0.05, CORNICE_BOT - 0.05),
    )
    oh = 0.08
    long_in = 0.64
    short_in = 0.34
    n_stones = 5

    for z_start, z_end in floors:
        span_z = z_end - z_start
        h_stone = span_z * 0.84 / n_stones
        gap = (span_z - n_stones * h_stone) / (n_stones - 1)
        for i in range(n_stones):
            zb = z_start + i * (h_stone + gap)
            zt = zb + h_stone
            is_long_x = (i % 2) == 0
            lx = long_in + oh if is_long_x else short_in + oh
            ly = short_in + oh if is_long_x else long_in + oh
            for sx in (-1.0, 1.0):
                for sy in (-1.0, 1.0):
                    x_out = sx * (HX + oh)
                    x_in = x_out - sx * lx
                    y_out = sy * (HY + oh)
                    y_in = y_out - sy * ly
                    span_box(x_in, x_out, y_in, y_out, zb, zt, "ivory")


def add_window_front(cx, z_gbot):
    z_gtop = z_gbot + WIN_GH
    z_mid = (z_gbot + z_gtop) * 0.5
    z_tr = z_gbot + WIN_LOWER_H + WIN_TRANSOM_H * 0.5
    hw_g = WIN_GW * 0.5
    hw_o = WIN_OW * 0.5

    # Recessed glass pane
    span_box(cx - hw_g, cx + hw_g, -HY - 0.04, -HY, z_gbot, z_gtop, "glass")

    # Mullion and transom
    box(cx, -HY - 0.042, z_mid, 0.085, 0.036, WIN_GH, "ivory")
    box(cx, -HY - 0.042, z_tr, WIN_GW, 0.036, WIN_TRANSOM_H, "ivory")

    # Left and right jambs
    span_box(cx - hw_o, cx - hw_g, -HY - 0.10, -HY, z_gbot, z_gtop, "ivory")
    span_box(cx + hw_g, cx + hw_o, -HY - 0.10, -HY, z_gbot, z_gtop, "ivory")

    # Upper lintel and projecting cornice cap
    span_box(cx - hw_o, cx + hw_o, -HY - 0.10, -HY, z_gtop, z_gtop + 0.16, "ivory")
    span_box(cx - hw_o - 0.08, cx + hw_o + 0.08, -HY - 0.19, -HY, z_gtop + 0.16, z_gtop + 0.25, "ivory")

    # Projecting sill and pair of corbel brackets
    span_box(cx - hw_o - 0.07, cx + hw_o + 0.07, -HY - 0.20, -HY, z_gbot - 0.12, z_gbot, "ivory")
    for s in (-1.0, 1.0):
        bx = cx + s * (hw_o - 0.09)
        box(bx, -HY - 0.075, z_gbot - 0.18, 0.14, 0.15, 0.12, "ivory")


def add_window_side(sx, cy, z_gbot):
    z_gtop = z_gbot + WIN_GH
    z_mid = (z_gbot + z_gtop) * 0.5
    z_tr = z_gbot + WIN_LOWER_H + WIN_TRANSOM_H * 0.5
    hw_g = WIN_GW * 0.5
    hw_o = WIN_OW * 0.5
    xw = sx * HX

    # Recessed glass pane
    span_box(xw, xw + sx * 0.04, cy - hw_g, cy + hw_g, z_gbot, z_gtop, "glass")

    # Mullion and transom
    box(xw + sx * 0.042, cy, z_mid, 0.036, 0.085, WIN_GH, "ivory")
    box(xw + sx * 0.042, cy, z_tr, 0.036, WIN_GW, WIN_TRANSOM_H, "ivory")

    # Jambs
    span_box(xw, xw + sx * 0.10, cy - hw_o, cy - hw_g, z_gbot, z_gtop, "ivory")
    span_box(xw, xw + sx * 0.10, cy + hw_g, cy + hw_o, z_gbot, z_gtop, "ivory")

    # Upper lintel and projecting cornice cap
    span_box(xw, xw + sx * 0.10, cy - hw_o, cy + hw_o, z_gtop, z_gtop + 0.16, "ivory")
    span_box(xw, xw + sx * 0.19, cy - hw_o - 0.08, cy + hw_o + 0.08, z_gtop + 0.16, z_gtop + 0.25, "ivory")

    # Projecting sill and pair of corbel brackets
    span_box(xw, xw + sx * 0.20, cy - hw_o - 0.07, cy + hw_o + 0.07, z_gbot - 0.12, z_gbot, "ivory")
    for s in (-1.0, 1.0):
        by = cy + s * (hw_o - 0.09)
        box(xw + sx * 0.075, by, z_gbot - 0.18, 0.15, 0.14, 0.12, "ivory")


def build_windows():
    floor_gbot = (1.24, 4.60, 7.82)
    for fi, zb in enumerate(floor_gbot):
        for bx in BAY_XS:
            if fi == 0 and abs(bx) < 0.01:
                continue
            add_window_front(bx, zb)
        for sx in (-1.0, 1.0):
            for by in BAY_YS:
                add_window_side(sx, by, zb)


def build_gables_and_diamonds():
    z_gstart = 10.50
    z_gend = Z_RIDGE - 0.14
    n_strips = 36
    dz = (z_gend - z_gstart) / n_strips
    s_out = 1.22
    bar = 0.15
    off = (s_out - bar) * 0.5
    s_in = s_out - 2.0 * bar + 0.04
    zd = 12.06
    c45 = math.sqrt(0.5)

    for sx in (-1.0, 1.0):
        xw = sx * HX
        x_in = xw - sx * 0.40

        # Brick gable triangle strips (edges buried inside raking cornice and roof slab)
        for i in range(n_strips):
            zb = z_gstart + i * dz
            zt = zb + dz + 0.01
            zc = (zb + zt) * 0.5
            half_y = max(0.08, (Z_RIDGE - zb) / ROOF_SLOPE - 0.02)
            span_box(x_in, xw, -half_y, half_y, zb, zt, "brick")

        # Diamond window rotated 45 deg in Y-Z plane
        box(xw + sx * 0.02, 0.0, zd, 0.04, s_in, s_in, "glass", 45.0, 0.0, 0.0)

        # Vertical & horizontal '+' mullions inside diamond
        mull_len = (s_out - 2.0 * bar) * math.sqrt(2.0) + 0.04
        box(xw + sx * 0.048, 0.0, zd, 0.036, 0.075, mull_len, "ivory")
        box(xw + sx * 0.048, 0.0, zd, 0.036, mull_len, 0.075, "ivory")

        # Outer 4-bar ivory diamond surround
        xf_b = xw + sx * 0.06
        bd = 0.12
        box(xf_b, -off * c45, zd + off * c45, bd, s_out, bar, "ivory", 45.0, 0.0, 0.0)
        box(xf_b, off * c45, zd - off * c45, bd, s_out, bar, "ivory", 45.0, 0.0, 0.0)
        box(xf_b, off * c45, zd + off * c45, bd, bar, s_out, "ivory", 45.0, 0.0, 0.0)
        box(xf_b, -off * c45, zd - off * c45, bd, bar, s_out, "ivory", 45.0, 0.0, 0.0)

        # Stepped ivory raking cornice beneath overhanging roof edge
        for sy in (-1.0, 1.0):
            rx = -sy * ROOF_DEG
            y_end = sy * (HY + ROOF_OH_Y - 0.10)
            y_top = y_end * 0.5
            z_top = Z_RIDGE - abs(y_top) * ROOF_SLOPE
            len_rk = abs(y_end) / ROOF_COS
            # Upper wider fascia (right under roof slab bottom)
            off_n1 = ROOF_T + 0.07
            y1 = y_top + sy * off_n1 * ROOF_SIN
            z1 = z_top - off_n1 * ROOF_COS
            box(xw + sx * 0.18, y1, z1, 0.36, len_rk, 0.14, "ivory", rx, 0.0, 0.0)
            # Lower stepped soffit molding
            off_n2 = ROOF_T + 0.19
            y2 = y_top + sy * off_n2 * ROOF_SIN
            z2 = z_top - off_n2 * ROOF_COS
            box(xw + sx * 0.09, y2, z2, 0.22, len_rk - 0.14, 0.10, "ivory", rx, 0.0, 0.0)

        # Clean apex join block for raking cornice
        box(xw + sx * 0.17, 0.0, Z_RIDGE - 0.26, 0.38, 0.30, 0.22, "ivory")


def add_roof_rib(x, y_lo, y_hi, sy, rib_w, rib_h):
    # y_lo and y_hi are distances from ridge (positive, 0 at ridge,HY+ROOF_OH_Y at eave)
    y_mid_abs = (y_lo + y_hi) * 0.5
    len_r = (y_hi - y_lo) / ROOF_COS
    y_top = sy * y_mid_abs
    z_top = Z_RIDGE - y_mid_abs * ROOF_SLOPE
    off_n = rib_h * 0.5 - 0.005
    yc = y_top + sy * off_n * ROOF_SIN
    zc = z_top + off_n * ROOF_COS
    rx = -sy * ROOF_DEG
    box(x, yc, zc, rib_w, len_r, rib_h, "slate", rx, 0.0, 0.0)


def build_roof_and_copper():
    roof_w = WALL_W + 2.0 * ROOF_OH_X
    slope_run = HY + ROOF_OH_Y
    slope_len = slope_run / ROOF_COS

    # Main front (-Y) and rear (+Y) slate roof slabs
    for sy in (-1.0, 1.0):
        y_top = sy * slope_run * 0.5
        z_top = Z_RIDGE - slope_run * 0.5 * ROOF_SLOPE
        off_n = ROOF_T * 0.5
        yc = y_top + sy * off_n * ROOF_SIN
        zc = z_top - off_n * ROOF_COS
        rx = -sy * ROOF_DEG
        box(0.0, yc, zc, roof_w, slope_len, ROOF_T, "slate", rx, 0.0, 0.0)

    # Standing seams across both slopes (split cleanly around front dormers)
    n_seams = 33
    x_first = -HX - ROOF_OH_X + 0.18
    x_last = HX + ROOF_OH_X - 0.18
    dx = (x_last - x_first) / (n_seams - 1)
    rib_w = 0.055
    rib_h = 0.055
    for i in range(n_seams):
        rx_pos = x_first + i * dx
        # Rear slope: continuous
        add_roof_rib(rx_pos, 0.08, slope_run - 0.03, 1.0, rib_w, rib_h)
        # Front slope: clip around dormers
        in_dormer = False
        for dcx in DORMER_XS:
            if abs(rx_pos - dcx) <= 0.90:
                in_dormer = True
                break
        if in_dormer:
            add_roof_rib(rx_pos, 0.08, 1.28, -1.0, rib_w, rib_h)
            add_roof_rib(rx_pos, 4.46, slope_run - 0.03, -1.0, rib_w, rib_h)
        else:
            add_roof_rib(rx_pos, 0.08, slope_run - 0.03, -1.0, rib_w, rib_h)

    # Copper ridge cap (continuous uninterrupted beam + raised crest)
    box(0.0, 0.0, Z_RIDGE + 0.02, roof_w + 0.08, 0.24, 0.12, "copper")
    box(0.0, 0.0, Z_RIDGE + 0.10, roof_w + 0.08, 0.10, 0.06, "copper")

    # Front and rear copper eave gutters
    for sy in (-1.0, 1.0):
        yg = sy * (HY + ROOF_OH_Y + 0.04)
        box(0.0, yg, 10.39, roof_w + 0.06, 0.15, 0.15, "copper")
        box(0.0, yg + sy * 0.02, 10.48, roof_w + 0.06, 0.17, 0.04, "copper")

    # 4 Copper downspouts (2 front, 2 rear) with octagonal shafts, straps, and swan-necks
    ds_xs = (-8.28, 8.28)
    for sx_pos in ds_xs:
        for sy in (-1.0, 1.0):
            yp = sy * (HY + 0.20)
            # Downspout shaft from ground to eave bend
            box(sx_pos, yp, 5.10, 0.105, 0.105, 10.20, "copper")
            box(sx_pos, yp, 5.10, 0.105, 0.105, 10.20, "copper", 0.0, 0.0, 45.0)
            # Mounting collar bands and lugs
            for zc in (0.35, 2.20, 4.10, 6.20, 8.40, 9.95):
                box(sx_pos, yp, zc, 0.145, 0.145, 0.06, "copper")
                box(sx_pos, yp - sy * 0.10, zc, 0.06, 0.18, 0.04, "copper")
            # Swan-neck offset connecting downspout up into gutter
            y_gut = sy * (HY + ROOF_OH_Y + 0.03)
            ym = (yp + y_gut) * 0.5
            dy_sn = abs(y_gut - yp)
            dz_sn = 0.24
            sn_len = math.sqrt(dy_sn * dy_sn + dz_sn * dz_sn)
            sn_rx = -sy * math.degrees(math.atan2(dz_sn, dy_sn))
            box(sx_pos, ym, 10.24, 0.10, sn_len, 0.10, "copper", sn_rx, 0.0, 0.0)
            box(sx_pos, y_gut, 10.33, 0.12, 0.12, 0.10, "copper")


def add_dormer(cx):
    y_f = -4.45
    hw = 0.74
    gw = 0.98
    z_sill_b = 11.12
    z_wb = 11.24
    z_wt = 12.22
    z_lint = 12.38
    z_corn = 12.48
    z_peak_top = 13.10
    z_tymp_top = 13.00
    d_rise = z_peak_top - 12.52
    d_hw_ref = 0.78
    d_slope = d_rise / d_hw_ref
    d_phi = math.atan(d_slope)
    d_phi_deg = math.degrees(d_phi)
    d_cos = math.cos(d_phi)
    d_sin = math.sin(d_phi)

    # Brick side cheeks stepped cleanly into main roof slope
    n_ck = 14
    dz_ck = (z_corn - z_sill_b) / n_ck
    for i in range(n_ck):
        zb = z_sill_b + i * dz_ck
        zt = zb + dz_ck + 0.01
        y_hit = -(Z_RIDGE - zb) / ROOF_SLOPE
        y_back = y_hit + 0.18
        for s in (-1.0, 1.0):
            xc = cx + s * (hw - 0.07)
            span_box(xc - 0.07, xc + 0.07, y_f, y_back, zb, zt, "brick")

    # Ivory front wall surround, 4-pane window, sill, cornice
    span_box(cx - hw - 0.06, cx + hw + 0.06, y_f - 0.15, y_f + 0.02, z_sill_b, z_wb, "ivory")
    span_box(cx - gw * 0.5, cx + gw * 0.5, y_f - 0.03, y_f + 0.03, z_wb, z_wt, "glass")
    # 2x2 cross mullions
    box(cx, y_f - 0.042, (z_wb + z_wt) * 0.5, 0.07, 0.032, z_wt - z_wb, "ivory")
    box(cx, y_f - 0.042, (z_wb + z_wt) * 0.5, gw, 0.032, 0.07, "ivory")
    # Left/right jambs & lintel
    span_box(cx - hw, cx - gw * 0.5, y_f - 0.09, y_f + 0.02, z_wb, z_wt, "ivory")
    span_box(cx + gw * 0.5, cx + hw, y_f - 0.09, y_f + 0.02, z_wb, z_wt, "ivory")
    span_box(cx - hw, cx + hw, y_f - 0.09, y_f + 0.02, z_wt, z_lint, "ivory")
    # Pediment base cornice
    span_box(cx - hw - 0.09, cx + hw + 0.09, y_f - 0.17, y_f + 0.02, z_lint, z_corn, "ivory")

    # Ivory triangular pediment tympanum (tucked tightly under copper roof)
    n_ped = 12
    dz_p = (z_tymp_top - z_corn) / n_ped
    hw_tymp_base = (z_tymp_top - z_corn) / d_slope
    for i in range(n_ped):
        zb = z_corn + i * dz_p
        zt = zb + dz_p + 0.01
        hwp = max(0.04, hw_tymp_base * (z_tymp_top - zb) / (z_tymp_top - z_corn))
        span_box(cx - hwp, cx + hwp, y_f - 0.09, y_f + 0.02, zb, zt, "ivory")

    # Copper gable roof planes (overhanging front, sides, and embedding into main roof)
    y_rf = y_f - 0.29
    y_rb = -1.28
    rf_len = y_rb - y_rf
    rf_yc = (y_rf + y_rb) * 0.5
    d_hw_roof = 0.90
    d_slen = d_hw_roof / d_cos
    d_t = 0.09
    for sx in (-1.0, 1.0):
        x_top = cx + sx * d_hw_roof * 0.5
        z_top = z_peak_top - d_hw_roof * 0.5 * d_slope
        off_n = d_t * 0.5
        xc = x_top - sx * off_n * d_sin
        zc = z_top - off_n * d_cos
        ry = sx * d_phi_deg
        box(xc, rf_yc, zc, d_slen, rf_len, d_t, "copper", 0.0, ry, 0.0)

        # Ivory raking pediment fascia tucked right under copper front overhang
        tr_hw = 0.85
        tr_slen = tr_hw / d_cos
        tx_top = cx + sx * tr_hw * 0.5
        tz_top = z_peak_top - tr_hw * 0.5 * d_slope
        off_t = d_t + 0.045
        txc = tx_top - sx * off_t * d_sin
        tzc = tz_top - off_t * d_cos
        box(txc, y_f - 0.09, tzc, tr_slen, 0.20, 0.08, "ivory", 0.0, ry, 0.0)

    # Copper dormer ridge cap
    box(cx, rf_yc, z_peak_top + 0.02, 0.12, rf_len + 0.02, 0.08, "copper")


def build_dormers():
    for dcx in DORMER_XS:
        add_dormer(dcx)


def add_chimney(cx, cy):
    # Brick shaft embedded deep in rear roof slope
    box(cx, cy, 13.81, 1.22, 0.92, 2.42, "brick")
    # Brick projecting corbel necking band
    box(cx, cy, 15.08, 1.36, 1.06, 0.12, "brick")
    # Dark slate overhanging cap slab
    box(cx, cy, 15.23, 1.48, 1.18, 0.18, "slate")

    # 2x2 octagonal iron chimney pots with top collars
    for dx in (-0.30, 0.30):
        for dy in (-0.22, 0.22):
            px = cx + dx
            py = cy + dy
            box(px, py, 15.55, 0.24, 0.24, 0.46, "iron")
            box(px, py, 15.55, 0.24, 0.24, 0.46, "iron", 0.0, 0.0, 45.0)
            box(px, py, 15.75, 0.28, 0.28, 0.06, "iron")
            box(px, py, 15.75, 0.28, 0.28, 0.06, "iron", 0.0, 0.0, 45.0)


def build_chimneys():
    for cx in (-2.5 * BAY_PX, 2.5 * BAY_PX):
        add_chimney(cx, 0.60)


def add_lantern(lx):
    yl = -HY - 0.22
    # Iron wall backplate & bracket arm
    box(lx, -HY - 0.02, 2.40, 0.10, 0.04, 0.22, "iron")
    box(lx, -HY - 0.12, 2.46, 0.04, 0.22, 0.04, "iron")
    # Top cap and crown
    box(lx, yl, 2.39, 0.20, 0.20, 0.06, "iron")
    box(lx, yl, 2.44, 0.12, 0.12, 0.05, "iron")
    # Glowing gold body
    box(lx, yl, 2.24, 0.15, 0.15, 0.24, "gold")
    # 4 corner cage bars
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            box(lx + sx * 0.075, yl + sy * 0.075, 2.24, 0.024, 0.024, 0.25, "iron")
    # Bottom plate & finial
    box(lx, yl, 2.10, 0.18, 0.18, 0.04, "iron")
    box(lx, yl, 2.05, 0.06, 0.06, 0.06, "iron")


def build_entrance():
    # 4 solid stone steps leading up to plinth top (Z = 0.60)
    step_w = 2.60
    step_hw = step_w * 0.5
    steps = (
        (0.00, 0.15, 1.36),
        (0.15, 0.30, 1.04),
        (0.30, 0.45, 0.72),
        (0.45, 0.60, 0.40),
    )
    for z0, z1, depth in steps:
        span_box(-step_hw, step_hw, -HY - depth, -HY, z0, z1, "stone")

    # Threshold stone sill
    span_box(-0.77, 0.77, -HY - 0.14, -HY, 0.56, 0.64, "stone")

    # Ivory door pilasters & top lintel (matches Bay 4 window outer width)
    span_box(-0.75, -0.59, -HY - 0.10, -HY, 0.60, 3.32, "ivory")
    span_box(0.59, 0.75, -HY - 0.10, -HY, 0.60, 3.32, "ivory")
    span_box(-0.75, 0.75, -HY - 0.10, -HY, 3.16, 3.32, "ivory")
    span_box(-0.59, 0.59, -HY - 0.09, -HY, 2.52, 2.62, "ivory")

    # Transom glass window + center mullion above doors
    span_box(-0.59, 0.59, -HY - 0.035, -HY, 2.62, 3.16, "glass")
    box(0.0, -HY - 0.042, 2.89, 0.08, 0.036, 0.54, "ivory")

    # Double wood doors with raised stiles/rails (2 recessed panels per leaf)
    for s in (-1.0, 1.0):
        xc = s * 0.295
        # Base leaf panel
        span_box(xc - 0.285, xc + 0.285, -HY - 0.032, -HY, 0.62, 2.52, "wood")
        # Raised outer stiles
        span_box(xc - 0.285, xc - 0.205, -HY - 0.052, -HY - 0.030, 0.62, 2.52, "wood")
        span_box(xc + 0.205, xc + 0.285, -HY - 0.052, -HY - 0.030, 0.62, 2.52, "wood")
        # Raised bottom, lock, and top rails
        span_box(xc - 0.205, xc + 0.205, -HY - 0.052, -HY - 0.030, 0.62, 0.80, "wood")
        span_box(xc - 0.205, xc + 0.205, -HY - 0.052, -HY - 0.030, 1.24, 1.40, "wood")
        span_box(xc - 0.205, xc + 0.205, -HY - 0.052, -HY - 0.030, 2.36, 2.52, "wood")

    # Dark center meeting seam & 2 gold vertical door handles
    box(0.0, -HY - 0.046, 1.57, 0.025, 0.028, 1.90, "iron")
    for s in (-1.0, 1.0):
        box(s * 0.085, -HY - 0.075, 1.56, 0.04, 0.05, 0.18, "gold")

    # Striped awning: 11 alternating red/ivory stripes (R-I-R-I-R-I-R-I-R-I-R)
    n_stripes = 11
    awn_w = 2.20
    sw = awn_w / n_stripes
    awn_y0 = -HY
    awn_y1 = -HY - 1.10
    awn_z0 = 3.44
    awn_z1 = 2.84
    dy_a = awn_y0 - awn_y1
    dz_a = awn_z0 - awn_z1
    awn_len = math.sqrt(dy_a * dy_a + dz_a * dz_a)
    awn_rad = math.atan2(dz_a, dy_a)
    awn_deg = math.degrees(awn_rad)
    awn_t = 0.06
    ay_mid = (awn_y0 + awn_y1) * 0.5 + (awn_t * 0.5) * math.sin(awn_rad)
    az_mid = (awn_z0 + awn_z1) * 0.5 - (awn_t * 0.5) * math.cos(awn_rad)

    for i in range(n_stripes):
        sx_c = -awn_w * 0.5 + (i + 0.5) * sw
        mat = "red" if (i % 2) == 0 else "ivory"
        # Sloping top stripe
        box(sx_c, ay_mid, az_mid, sw + 0.002, awn_len, awn_t, mat, awn_deg, 0.0, 0.0)
        # Hanging front vertical valance stripe
        box(sx_c, awn_y1 + 0.02, awn_z1 - 0.09, sw + 0.002, 0.04, 0.18, mat)

    # Subtle iron support arms & front roller bar under awning
    for s in (-1.0, 1.0):
        box(s * (awn_w * 0.5 - 0.04), -HY - 0.53, 2.82, 0.04, 1.06, 0.04, "iron")
        box(s * (awn_w * 0.5 - 0.04), -HY - 0.03, 3.12, 0.04, 0.06, 0.64, "iron")
    box(0.0, awn_y1 + 0.05, 2.82, awn_w - 0.04, 0.04, 0.04, "iron")

    # 2 Flanking wall lanterns centered on brick piers beside the door
    add_lantern(-1.175)
    add_lantern(1.175)


def add_balcony(cx, width, z_slab_bot, bracket_xs):
    hw = width * 0.5
    depth = 0.90
    slab_t = 0.12
    z_slab_top = z_slab_bot + slab_t
    y_front = -HY - depth
    rail_h = 0.88
    z_top = z_slab_top + rail_h
    z_bot_rail = z_slab_top + 0.09

    # Solid iron floor slab
    span_box(cx - hw, cx + hw, y_front, -HY, z_slab_bot, z_slab_top, "iron")

    # 4 corner posts (front thicker with gold ball finials)
    x0 = cx - hw + 0.04
    x1 = cx + hw - 0.04
    yf_p = y_front + 0.04
    yb_p = -HY - 0.06
    for px in (x0, x1):
        box(px, yf_p, (z_slab_top + z_top) * 0.5, 0.075, 0.075, rail_h, "iron")
        box(px, yb_p, (z_slab_top + z_top) * 0.5, 0.065, 0.065, rail_h, "iron")
        # Post cap & gold ball finial on front corners
        box(px, yf_p, z_top + 0.015, 0.095, 0.095, 0.03, "iron")
        box(px, yf_p, z_top + 0.07, 0.09, 0.09, 0.085, "gold")
        box(px, yf_p, z_top + 0.07, 0.09, 0.09, 0.085, "gold", 0.0, 0.0, 45.0)

    # Front and side top handrails & bottom rails
    box(cx, yf_p, z_top, width, 0.065, 0.055, "iron")
    box(cx, yf_p, z_bot_rail, width - 0.04, 0.045, 0.04, "iron")
    for px in (x0, x1):
        box(px, (yf_p + yb_p) * 0.5, z_top, 0.06, depth - 0.08, 0.05, "iron")
        box(px, (yf_p + yb_p) * 0.5, z_bot_rail, 0.04, depth - 0.10, 0.04, "iron")

    # Vertical front balusters
    bar_h = z_top - z_bot_rail
    bar_zc = (z_top + z_bot_rail) * 0.5
    n_front = int(round((x1 - x0) / 0.18))
    dx = (x1 - x0) / n_front
    for i in range(1, n_front):
        bx = x0 + i * dx
        box(bx, yf_p, bar_zc, 0.03, 0.03, bar_h, "iron")

    # Vertical side return balusters
    n_side = 4
    dy = (yb_p - yf_p) / n_side
    for px in (x0, x1):
        for j in range(1, n_side):
            by = yf_p + j * dy
            box(px, by, bar_zc, 0.03, 0.03, bar_h, "iron")

    # Diagonal under-slab iron support brackets
    brk_dy = 0.80
    brk_dz = 0.64
    brk_len = math.sqrt(brk_dy * brk_dy + brk_dz * brk_dz)
    brk_rx = -math.degrees(math.atan2(brk_dz, brk_dy))
    brk_yc = -HY - brk_dy * 0.5
    brk_zc = z_slab_bot - brk_dz * 0.5
    for bx in bracket_xs:
        box(bx, brk_yc, brk_zc, 0.065, brk_len, 0.065, "iron", brk_rx, 0.0, 0.0)
        box(bx, brk_yc, z_slab_bot - 0.025, 0.075, brk_dy, 0.04, "iron")
        box(bx, -HY - 0.025, z_slab_bot - brk_dz, 0.10, 0.04, 0.14, "iron")


def build_balconies():
    # Floor 2 left & right balconies (centered over bays 1-2 and 6-7)
    add_balcony(-2.5 * BAY_PX, 4.44, 3.98, (-8.00, -2.5 * BAY_PX, -3.74))
    add_balcony(2.5 * BAY_PX, 4.44, 3.98, (3.74, 2.5 * BAY_PX, 8.00))
    # Floor 3 center balcony (centered over bay 4, overlapping halves of bays 3 & 5)
    add_balcony(0.0, 4.10, 7.28, (-0.5 * BAY_PX, 0.5 * BAY_PX))


build_core_and_trim()
build_quoins()
build_windows()
build_gables_and_diamonds()
build_roof_and_copper()
build_dormers()
build_chimneys()
build_entrance()
build_balconies()

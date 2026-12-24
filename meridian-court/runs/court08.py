# Meridian Court - court08.py
# Units: metres. Ground Z=0. Front faces -Y. Top view +Y up.
# Anchors: front range outer main walls x=-17..17, y=-12..-4.
# Overall height including flagpole tip: 33.84 m.

# ---------------------------------------------------------------------------
# Safe primitive wrappers (keep extents strictly positive, n in 3..64)
# ---------------------------------------------------------------------------
_COUNT = [0]
_MAX_PRIMS = 11950


def _b(x, y, z, w, d, h, m, rx=0.0, ry=0.0, rz=0.0):
    if _COUNT[0] >= _MAX_PRIMS:
        return
    if w <= 0.002 or d <= 0.002 or h <= 0.002:
        return
    _COUNT[0] += 1
    box(x, y, z, w, d, h, m, rx=rx, ry=ry, rz=rz)


def _d(x, y, z, r0, r1, h, n, m, phase=0.0):
    if _COUNT[0] >= _MAX_PRIMS:
        return
    if r0 <= 0.002 or r1 <= 0.002 or h <= 0.002:
        return
    ni = max(3, min(64, int(round(n))))
    _COUNT[0] += 1
    drum(x, y, z, r0, r1, h, ni, m, phase=phase)


# ---------------------------------------------------------------------------
# Oriented beam helpers (box applies rotations in X, then Y, then Z order)
# ---------------------------------------------------------------------------
def beam_yz(x, y0, z0, y1, z1, w, thick, m):
    dy = y1 - y0
    dz = z1 - z0
    ln = math.sqrt(dy * dy + dz * dz)
    if ln <= 0.003:
        return
    rx = math.degrees(math.atan2(dz, dy))
    _b(x, 0.5 * (y0 + y1), 0.5 * (z0 + z1), w, ln, thick, m, rx=rx)


def beam_xz(x0, z0, x1, z1, y, d, thick, m):
    dx = x1 - x0
    dz = z1 - z0
    ln = math.sqrt(dx * dx + dz * dz)
    if ln <= 0.003:
        return
    ry = math.degrees(math.atan2(-dz, dx))
    _b(0.5 * (x0 + x1), y, 0.5 * (z0 + z1), ln, d, thick, m, ry=ry)


def beam_xy(x0, y0, x1, y1, z, width, h, m):
    dx = x1 - x0
    dy = y1 - y0
    ln = math.sqrt(dx * dx + dy * dy)
    if ln <= 0.003:
        return
    rz = math.degrees(math.atan2(dy, dx))
    _b(0.5 * (x0 + x1), 0.5 * (y0 + y1), z, ln, width, h, m, rz=rz)


def beam_3d(x0, y0, z0, x1, y1, z1, w, h, m):
    dx = x1 - x0
    dy = y1 - y0
    dz = z1 - z0
    rxy = math.sqrt(dx * dx + dy * dy)
    ln = math.sqrt(rxy * rxy + dz * dz)
    if ln <= 0.003:
        return
    ry = math.degrees(math.atan2(-dz, rxy))
    rz = math.degrees(math.atan2(dy, dx))
    _b(0.5 * (x0 + x1), 0.5 * (y0 + y1), 0.5 * (z0 + z1), ln, w, h, m,
       rx=0.0, ry=ry, rz=rz)


# ---------------------------------------------------------------------------
# Key global coordinates and floor elevations
# ---------------------------------------------------------------------------
Z_PLINTH = 0.70
Z_F1_TOP = 4.70
Z_F2_TOP = 8.35
Z_F3_TOP = 11.80
Z_FR_RIDGE = 15.65

FR_X0, FR_X1 = -17.0, 17.0
FR_Y0, FR_Y1 = -12.0, -4.0
FR_YC = -8.0
EAVE_OV = 0.35

# Clock tower
T_X0, T_X1 = -15.2, -9.4
T_Y0, T_Y1 = -15.4, -9.6
T_CX = 0.5 * (T_X0 + T_X1)
T_CY = 0.5 * (T_Y0 + T_Y1)
T_W = T_X1 - T_X0
T_D = T_Y1 - T_Y0

# Rotunda
R_CX, R_CY = 13.0, -11.5
R_WALL = 4.05
R_DOME = 4.48
R_DOME_BASE = 12.10
R_DOME_H = 4.45

# Wings (symmetric widths: 8.4 | 17.2 courtyard | 8.4)
WW_X0, WW_X1 = -17.0, -8.6
WW_Y0, WW_Y1 = -4.0, 14.0
WW_CX = 0.5 * (WW_X0 + WW_X1)

EW_X0, EW_X1 = 8.6, 17.0
EW_Y0, EW_Y1 = -4.0, 8.0
EW_CX = 0.5 * (EW_X0 + EW_X1)
EW_RIDGE = 12.20

# Front arcade openings (3 real through-arches)
ARCH_CENTERS = [-6.8, -0.9, 5.0]
ARCH_R = 2.10
ARCH_SPRING = 2.10

# Front range window X positions (6 bays above arcade)
FR_WIN_X = [-6.8, -3.85, -0.9, 2.05, 5.0, 7.95]
FR_BACK_WIN_X = [-6.8, -3.85, -0.9, 2.05, 5.0, 7.50]

# Glass bridge
BR_X0, BR_X1 = -8.65, 8.65
BR_Y0, BR_Y1 = 0.90, 4.30
BR_YC = 0.5 * (BR_Y0 + BR_Y1)
BR_HALF_W = 0.5 * (BR_Y1 - BR_Y0)
BR_DECK_Z = 4.92
BR_SPRING_Z = 6.80

# Spiral stair
ST_CX, ST_CY = 6.85, 6.15
ST_R = 1.65


# ---------------------------------------------------------------------------
# Architectural detail helpers
# ---------------------------------------------------------------------------
def quoins_corner(cx, cy, sx, sy, z0, z1, step=0.46, proud=0.07):
    """Alternating long/short rusticated ivory quoins at a building corner.
    sx, sy are outward corner signs (+1 or -1)."""
    count = int((z1 - z0) / step)
    if count < 1:
        return
    dz = (z1 - z0) / count
    bh = dz * 0.84
    for i in range(count):
        zc = z0 + (i + 0.5) * dz
        if i % 2 == 0:
            wx, wy = 0.62, 0.34
        else:
            wx, wy = 0.34, 0.62
        qx = cx - sx * (0.5 * wx - proud)
        qy = cy - sy * (0.5 * wy - proud)
        _b(qx, qy, zc, wx, wy, bh, 'ivory')


def gable_fill_y(xc, y, wall_t, half_w, z0, z_peak, m='brick', slices=20):
    """Fill brick gable triangle normal to Y (faces +-Y)."""
    dz = (z_peak - z0) / slices
    for i in range(slices):
        t = (i + 0.65) / slices
        hw = half_w * (1.0 - t) - 0.05
        if hw > 0.04:
            _b(xc, y, z0 + (i + 0.5) * dz, 2.0 * hw, wall_t, dz + 0.015, m)


def gable_fill_x(x, yc, wall_t, half_d, z0, z_peak, m='brick', slices=20):
    """Fill brick gable triangle normal to X (faces +-X)."""
    dz = (z_peak - z0) / slices
    for i in range(slices):
        t = (i + 0.65) / slices
        hd = half_d * (1.0 - t) - 0.05
        if hd > 0.04:
            _b(x, yc, z0 + (i + 0.5) * dz, wall_t, 2.0 * hd, dz + 0.015, m)


def rect_window(cx, cy, z_sill, w, h, face, mat_mull='ivory'):
    """Rectangular brick-wall window with ivory surround, keystone, mullions."""
    sill_h = 0.14
    head_h = 0.22
    jamb_w = 0.13
    g_out = 0.035
    j_out = 0.075
    s_out = 0.13
    z_mid = z_sill + 0.5 * h
    z_head = z_sill + h + 0.5 * head_h

    if face == '-Y' or face == '+Y':
        sn = -1.0 if face == '-Y' else 1.0
        _b(cx, cy + sn * g_out, z_mid, w, 0.05, h, 'glass')
        _b(cx, cy + sn * j_out, z_mid, 0.055, 0.07, h, mat_mull)
        _b(cx, cy + sn * j_out, z_sill + 0.56 * h, w, 0.07, 0.055, mat_mull)
        # Jambs
        _b(cx - 0.5 * w - 0.5 * jamb_w, cy + sn * j_out, z_mid,
           jamb_w, 0.11, h, 'ivory')
        _b(cx + 0.5 * w + 0.5 * jamb_w, cy + sn * j_out, z_mid,
           jamb_w, 0.11, h, 'ivory')
        # Sill
        _b(cx, cy + sn * s_out, z_sill - 0.5 * sill_h,
           w + 2.0 * jamb_w + 0.10, 0.22, sill_h, 'ivory')
        # Lintel + keystone
        _b(cx, cy + sn * (j_out + 0.025), z_head,
           w + 2.0 * jamb_w + 0.08, 0.16, head_h, 'ivory')
        _b(cx, cy + sn * (j_out + 0.055), z_head + 0.04,
           0.26, 0.18, head_h + 0.14, 'ivory')
    else:
        sn = -1.0 if face == '-X' else 1.0
        _b(cx + sn * g_out, cy, z_mid, 0.05, w, h, 'glass')
        _b(cx + sn * j_out, cy, z_mid, 0.07, 0.055, h, mat_mull)
        _b(cx + sn * j_out, cy, z_sill + 0.56 * h, 0.07, w, 0.055, mat_mull)
        _b(cx + sn * j_out, cy - 0.5 * w - 0.5 * jamb_w, z_mid,
           0.11, jamb_w, h, 'ivory')
        _b(cx + sn * j_out, cy + 0.5 * w + 0.5 * jamb_w, z_mid,
           0.11, jamb_w, h, 'ivory')
        _b(cx + sn * s_out, cy, z_sill - 0.5 * sill_h,
           0.22, w + 2.0 * jamb_w + 0.10, sill_h, 'ivory')
        _b(cx + sn * (j_out + 0.025), cy, z_head,
           0.16, w + 2.0 * jamb_w + 0.08, head_h, 'ivory')
        _b(cx + sn * (j_out + 0.055), cy, z_head + 0.04,
           0.18, 0.26, head_h + 0.14, 'ivory')


def arched_window(cx, cy, z_sill, w, h_rect, face, mat_mull='ivory',
                  arch_segs=8):
    """Semicircular arched brick-wall window with ivory voussoir ring, keystone,
    sill, jambs, fanlight glass and mullions."""
    r = 0.5 * w
    z_sp = z_sill + h_rect
    jamb_w = 0.13
    sill_h = 0.14
    g_out = 0.035
    j_out = 0.075
    s_out = 0.13
    z_mid = z_sill + 0.5 * h_rect
    r_arch = r + 0.068
    seg_len = (math.pi * r_arch) / arch_segs * 1.18

    if face == '-Y' or face == '+Y':
        sn = -1.0 if face == '-Y' else 1.0
        _b(cx, cy + sn * g_out, z_mid, w, 0.05, h_rect, 'glass')
        # Fanlight glass slices
        nsl = 5
        dz = r / nsl
        for i in range(nsl):
            zc = z_sp + (i + 0.5) * dz
            val = max(0.0, r * r - (zc - z_sp) * (zc - z_sp))
            sw = 2.0 * math.sqrt(val)
            if sw > 0.05:
                _b(cx, cy + sn * g_out, zc, sw, 0.05, dz + 0.015, 'glass')
        # Mullions
        _b(cx, cy + sn * j_out, z_sill + 0.5 * (h_rect + r),
           0.055, 0.07, h_rect + r, mat_mull)
        _b(cx, cy + sn * j_out, z_sp, w, 0.07, 0.06, mat_mull)
        _b(cx, cy + sn * j_out, z_sill + 0.5 * h_rect, w, 0.07, 0.05, mat_mull)
        # Jambs + impost caps + sill
        _b(cx - r - 0.5 * jamb_w, cy + sn * j_out, z_mid,
           jamb_w, 0.11, h_rect, 'ivory')
        _b(cx + r + 0.5 * jamb_w, cy + sn * j_out, z_mid,
           jamb_w, 0.11, h_rect, 'ivory')
        _b(cx - r - 0.5 * jamb_w, cy + sn * (j_out + 0.02), z_sp,
           jamb_w + 0.08, 0.14, 0.10, 'ivory')
        _b(cx + r + 0.5 * jamb_w, cy + sn * (j_out + 0.02), z_sp,
           jamb_w + 0.08, 0.14, 0.10, 'ivory')
        _b(cx, cy + sn * s_out, z_sill - 0.5 * sill_h,
           w + 2.0 * jamb_w + 0.10, 0.22, sill_h, 'ivory')
        # Semicircular ivory arch surround
        for k in range(arch_segs):
            th = math.pi * (k + 0.5) / arch_segs
            ax = cx + r_arch * math.cos(th)
            az = z_sp + r_arch * math.sin(th)
            ry = math.degrees(th - 0.5 * math.pi)
            _b(ax, cy + sn * (j_out + 0.02), az,
               seg_len, 0.14, 0.15, 'ivory', ry=ry)
        # Keystone
        _b(cx, cy + sn * (j_out + 0.055), z_sp + r_arch + 0.03,
           0.24, 0.17, 0.28, 'ivory')
    else:
        sn = -1.0 if face == '-X' else 1.0
        _b(cx + sn * g_out, cy, z_mid, 0.05, w, h_rect, 'glass')
        nsl = 5
        dz = r / nsl
        for i in range(nsl):
            zc = z_sp + (i + 0.5) * dz
            val = max(0.0, r * r - (zc - z_sp) * (zc - z_sp))
            sw = 2.0 * math.sqrt(val)
            if sw > 0.05:
                _b(cx + sn * g_out, cy, zc, 0.05, sw, dz + 0.015, 'glass')
        _b(cx + sn * j_out, cy, z_sill + 0.5 * (h_rect + r),
           0.07, 0.055, h_rect + r, mat_mull)
        _b(cx + sn * j_out, cy, z_sp, 0.07, w, 0.06, mat_mull)
        _b(cx + sn * j_out, cy, z_sill + 0.5 * h_rect, 0.07, w, 0.05, mat_mull)
        _b(cx + sn * j_out, cy - r - 0.5 * jamb_w, z_mid,
           0.11, jamb_w, h_rect, 'ivory')
        _b(cx + sn * j_out, cy + r + 0.5 * jamb_w, z_mid,
           0.11, jamb_w, h_rect, 'ivory')
        _b(cx + sn * (j_out + 0.02), cy - r - 0.5 * jamb_w, z_sp,
           0.14, jamb_w + 0.08, 0.10, 'ivory')
        _b(cx + sn * (j_out + 0.02), cy + r + 0.5 * jamb_w, z_sp,
           0.14, jamb_w + 0.08, 0.10, 'ivory')
        _b(cx + sn * s_out, cy, z_sill - 0.5 * sill_h,
           0.22, w + 2.0 * jamb_w + 0.10, sill_h, 'ivory')
        for k in range(arch_segs):
            th = math.pi * (k + 0.5) / arch_segs
            ay = cy + r_arch * math.cos(th)
            az = z_sp + r_arch * math.sin(th)
            rx = math.degrees(th - 0.5 * math.pi)
            _b(cx + sn * (j_out + 0.02), ay, az,
               0.14, seg_len, 0.15, 'ivory', rx=rx)
        _b(cx + sn * (j_out + 0.055), cy, z_sp + r_arch + 0.03,
           0.17, 0.24, 0.28, 'ivory')


def cyl_arched_window(ccx, ccy, rad, theta_deg, z_sill, w, h_rect):
    """Arched window mounted tangent on a vertical cylinder at angle theta_deg
    (0 = +X, -90 = -Y)."""
    th_r = math.radians(theta_deg)
    ca = math.cos(th_r)
    sa = math.sin(th_r)
    # Radial unit (ca, sa), tangent unit (-sa, ca)
    def pt(dr, u):
        rr = rad + dr
        return ccx + rr * ca - u * sa, ccy + rr * sa + u * ca

    r = 0.5 * w
    z_sp = z_sill + h_rect
    z_mid = z_sill + 0.5 * h_rect
    jamb_w = 0.12
    sill_h = 0.14
    r_arch = r + 0.064
    arch_segs = 8
    seg_len = (math.pi * r_arch) / arch_segs * 1.18

    # Glass rect + fanlight
    px, py = pt(0.02, 0.0)
    _b(px, py, z_mid, 0.06, w, h_rect, 'glass', rz=theta_deg)
    nsl = 5
    dz = r / nsl
    for i in range(nsl):
        zc = z_sp + (i + 0.5) * dz
        val = max(0.0, r * r - (zc - z_sp) * (zc - z_sp))
        sw = 2.0 * math.sqrt(val)
        if sw > 0.05:
            _b(px, py, zc, 0.06, sw, dz + 0.015, 'glass', rz=theta_deg)
    # Mullions
    mx, my = pt(0.06, 0.0)
    _b(mx, my, z_sill + 0.5 * (h_rect + r), 0.06, 0.055, h_rect + r,
       'ivory', rz=theta_deg)
    _b(mx, my, z_sp, 0.06, w, 0.055, 'ivory', rz=theta_deg)
    _b(mx, my, z_sill + 0.5 * h_rect, 0.06, w, 0.05, 'ivory', rz=theta_deg)
    # Jambs + imposts + sill
    for sgn in (-1.0, 1.0):
        jx, jy = pt(0.06, sgn * (r + 0.5 * jamb_w))
        _b(jx, jy, z_mid, 0.13, jamb_w, h_rect, 'ivory', rz=theta_deg)
        _b(jx, jy, z_sp, 0.16, jamb_w + 0.06, 0.09, 'ivory', rz=theta_deg)
    sx, sy = pt(0.11, 0.0)
    _b(sx, sy, z_sill - 0.5 * sill_h, 0.24, w + 2.0 * jamb_w + 0.10, sill_h,
       'ivory', rz=theta_deg)
    # Arch ring in local YZ rotated by rz=theta_deg
    for k in range(arch_segs):
        phi = math.pi * (k + 0.5) / arch_segs
        u = r_arch * math.cos(phi)
        az = z_sp + r_arch * math.sin(phi)
        ax, ay = pt(0.075, u)
        rx = math.degrees(phi - 0.5 * math.pi)
        _b(ax, ay, az, 0.14, seg_len, 0.14, 'ivory', rx=rx, rz=theta_deg)
    kx, ky = pt(0.10, 0.0)
    _b(kx, ky, z_sp + r_arch + 0.03, 0.18, 0.22, 0.26, 'ivory', rz=theta_deg)


def balcony_along_x(x0, x1, y_wall, out_dir, proj, z_deck, rail_h=1.00):
    """Ivory stone balcony slab + corbels + iron balustrade facing -Y/+Y."""
    xc = 0.5 * (x0 + x1)
    w = x1 - x0
    slab_h = 0.24
    yc = y_wall + out_dir * (0.5 * proj)
    y_out = y_wall + out_dir * (proj - 0.06)
    _b(xc, yc, z_deck + 0.5 * slab_h, w, proj, slab_h, 'ivory')
    # Corbel brackets
    n_corb = max(3, int(round(w / 0.85)))
    for i in range(n_corb):
        tx = x0 + 0.28 + i * (w - 0.56) / max(1, n_corb - 1)
        _b(tx, y_wall + out_dir * (0.34 * proj), z_deck - 0.16,
           0.20, 0.68 * proj, 0.32, 'ivory')
        _b(tx, y_wall + out_dir * (0.18 * proj), z_deck - 0.38,
           0.16, 0.36 * proj, 0.18, 'ivory')
    # Iron rails & posts
    z_top = z_deck + slab_h + rail_h
    z_bot = z_deck + slab_h + 0.09
    z_mid = 0.5 * (z_top + z_bot)
    bh = z_top - z_bot
    _b(xc, y_out, z_top, w - 0.06, 0.07, 0.065, 'iron')
    _b(xc, y_out, z_bot, w - 0.06, 0.06, 0.05, 'iron')
    for sx in (x0 + 0.06, x1 - 0.06):
        _b(sx, yc, z_top, 0.07, proj - 0.06, 0.065, 'iron')
        _b(sx, yc, z_bot, 0.06, proj - 0.06, 0.05, 'iron')
        _b(sx, y_out, z_mid + 0.02, 0.085, 0.085, rail_h + 0.04, 'iron')
        _b(sx, y_wall + out_dir * 0.06, z_mid + 0.02, 0.08, 0.08,
           rail_h + 0.04, 'iron')
    # Front balusters
    n_bal = max(4, int(round((w - 0.32) / 0.23)))
    for i in range(n_bal):
        bx = x0 + 0.18 + i * (w - 0.36) / max(1, n_bal - 1)
        _b(bx, y_out, z_mid, 0.042, 0.042, bh, 'iron')
    # Side balusters
    n_sb = max(2, int(round((proj - 0.24) / 0.23)))
    for sx in (x0 + 0.06, x1 - 0.06):
        for i in range(n_sb):
            by = y_wall + out_dir * (0.18 + i * (proj - 0.34) / max(1, n_sb - 1))
            _b(sx, by, z_mid, 0.042, 0.042, bh, 'iron')


def balcony_along_y(x_wall, out_dir, y0, y1, proj, z_deck, rail_h=1.00):
    """Ivory stone balcony slab + corbels + iron balustrade facing -X/+X."""
    yc = 0.5 * (y0 + y1)
    d = y1 - y0
    slab_h = 0.24
    xc = x_wall + out_dir * (0.5 * proj)
    x_out = x_wall + out_dir * (proj - 0.06)
    _b(xc, yc, z_deck + 0.5 * slab_h, proj, d, slab_h, 'ivory')
    n_corb = max(3, int(round(d / 0.90)))
    for i in range(n_corb):
        ty = y0 + 0.30 + i * (d - 0.60) / max(1, n_corb - 1)
        _b(x_wall + out_dir * (0.34 * proj), ty, z_deck - 0.16,
           0.68 * proj, 0.20, 0.32, 'ivory')
        _b(x_wall + out_dir * (0.18 * proj), ty, z_deck - 0.38,
           0.36 * proj, 0.16, 0.18, 'ivory')
    z_top = z_deck + slab_h + rail_h
    z_bot = z_deck + slab_h + 0.09
    z_mid = 0.5 * (z_top + z_bot)
    bh = z_top - z_bot
    _b(x_out, yc, z_top, 0.07, d - 0.06, 0.065, 'iron')
    _b(x_out, yc, z_bot, 0.06, d - 0.06, 0.05, 'iron')
    for sy in (y0 + 0.06, y1 - 0.06):
        _b(xc, sy, z_top, proj - 0.06, 0.07, 0.065, 'iron')
        _b(xc, sy, z_bot, proj - 0.06, 0.06, 0.05, 'iron')
        _b(x_out, sy, z_mid + 0.02, 0.085, 0.085, rail_h + 0.04, 'iron')
        _b(x_wall + out_dir * 0.06, sy, z_mid + 0.02, 0.08, 0.08,
           rail_h + 0.04, 'iron')
    n_bal = max(4, int(round((d - 0.32) / 0.25)))
    for i in range(n_bal):
        by = y0 + 0.18 + i * (d - 0.36) / max(1, n_bal - 1)
        _b(x_out, by, z_mid, 0.042, 0.042, bh, 'iron')
    n_sb = max(2, int(round((proj - 0.24) / 0.25)))
    for sy in (y0 + 0.06, y1 - 0.06):
        for i in range(n_sb):
            bx = x_wall + out_dir * (0.18 + i * (proj - 0.34) / max(1, n_sb - 1))
            _b(bx, sy, z_mid, 0.042, 0.042, bh, 'iron')


def chimney(cx, cy, z_bot, z_top, w=1.08, d=1.08):
    """Brick chimney shaft with ivory projecting cornice cap and dark flue."""
    cap_h = 0.38
    neck_h = 0.12
    shaft_top = z_top - cap_h
    sh_h = shaft_top - z_bot
    _b(cx, cy, z_bot + 0.5 * sh_h, w, d, sh_h, 'brick')
    _b(cx, cy, shaft_top - 0.5 * neck_h, w + 0.14, d + 0.14, neck_h, 'ivory')
    _b(cx, cy, shaft_top + 0.5 * cap_h, w + 0.28, d + 0.28, cap_h, 'ivory')
    _b(cx, cy, z_top + 0.05, 0.52 * w, 0.52 * d, 0.12, 'iron')


# ---------------------------------------------------------------------------
# 1. Front Range (x=-17..17, y=-12..-4) with 3 real through-arches + dormers
# ---------------------------------------------------------------------------
def build_front_range():
    depth = FR_Y1 - FR_Y0  # 8.0

    # Ground floor solid piers between arches (y=-12..-4, full depth)
    pier_spans = [
        (FR_X0, ARCH_CENTERS[0] - ARCH_R),       # -17.0 .. -8.9
        (ARCH_CENTERS[0] + ARCH_R, ARCH_CENTERS[1] - ARCH_R),  # -4.7 .. -3.0
        (ARCH_CENTERS[1] + ARCH_R, ARCH_CENTERS[2] - ARCH_R),  #  1.2 ..  2.9
        (ARCH_CENTERS[2] + ARCH_R, FR_X1),       #   7.1 .. 17.0
    ]
    for (x0, x1) in pier_spans:
        w = x1 - x0
        xc = 0.5 * (x0 + x1)
        _b(xc, FR_YC, 0.5 * Z_F1_TOP, w, depth, Z_F1_TOP, 'brick')
        # Stone plinth projecting cleanly along front, rear, and arch sides
        _b(xc, FR_YC, 0.5 * Z_PLINTH, w + 0.16, depth + 0.20, Z_PLINTH, 'stone')

    # Solid spandrel band above arch crowns (z=4.20..4.70)
    arch_crown = ARCH_SPRING + ARCH_R
    _b(0.0, FR_YC, 0.5 * (arch_crown + Z_F1_TOP),
       FR_X1 - FR_X0, depth, Z_F1_TOP - arch_crown, 'brick')

    # Three true through-arches (smooth barrel vaults + voussoirs + trusses)
    n_sp = 20
    sp_dz = (arch_crown - ARCH_SPRING) / n_sp
    n_seg = 18
    for acx in ARCH_CENTERS:
        # Brick spandrel slices from springing to crown (full 8m depth)
        for i in range(n_sp):
            zb = ARCH_SPRING + i * sp_dz
            zc = zb + 0.5 * sp_dz
            dz_a = zb - ARCH_SPRING
            dx_open = math.sqrt(max(0.0, ARCH_R * ARCH_R - dz_a * dz_a))
            sw = ARCH_R - dx_open
            if sw > 0.025:
                _b(acx - ARCH_R + 0.5 * sw, FR_YC, zc, sw, depth,
                   sp_dz + 0.015, 'brick')
                _b(acx + ARCH_R - 0.5 * sw, FR_YC, zc, sw, depth,
                   sp_dz + 0.015, 'brick')

        # Smooth tangential brick barrel-vault soffit across full 8.0m depth
        r_mid = ARCH_R + 0.13
        seg_l = (math.pi * r_mid) / n_seg * 1.15
        for k in range(n_seg):
            th = math.pi * (k + 0.5) / n_seg
            ax = acx + r_mid * math.cos(th)
            az = ARCH_SPRING + r_mid * math.sin(th)
            ry = math.degrees(th - 0.5 * math.pi)
            _b(ax, FR_YC, az, seg_l, depth + 0.02, 0.26, 'brick', ry=ry)

        # Front (-Y) and rear (+Y) ivory pilasters, quoins, imposts, voussoirs
        for y_face, sn in ((FR_Y0, -1.0), (FR_Y1, 1.0)):
            # Rusticated ivory pier pilasters up to springing
            for side in (-1.0, 1.0):
                px = acx + side * (ARCH_R + 0.19)
                for q in range(4):
                    qz = Z_PLINTH + (q + 0.5) * (ARCH_SPRING - Z_PLINTH) / 4.0
                    qw = 0.42 if q % 2 == 0 else 0.32
                    _b(px, y_face + sn * 0.09, qz, qw, 0.20, 0.30, 'ivory')
                # Impost cap
                _b(acx + side * (ARCH_R + 0.18), y_face + sn * 0.12,
                   ARCH_SPRING, 0.52, 0.26, 0.18, 'ivory')
            # Ivory radial voussoirs around arch opening
            rv = ARCH_R + 0.18
            vlen = (math.pi * rv) / n_seg * 0.94
            for k in range(n_seg):
                th = math.pi * (k + 0.5) / n_seg
                ax = acx + rv * math.cos(th)
                az = ARCH_SPRING + rv * math.sin(th)
                ry = math.degrees(th - 0.5 * math.pi)
                _b(ax, y_face + sn * 0.10, az, vlen, 0.22, 0.34, 'ivory', ry=ry)
            # Central ivory keystone
            _b(acx, y_face + sn * 0.14, ARCH_SPRING + ARCH_R + 0.20,
               0.36, 0.26, 0.48, 'ivory')

            # Decorative iron X-braced arch tie-truss recessed inside opening
            yt = y_face - sn * 0.32
            z_tie = 3.55
            dx_tie = math.sqrt(max(0.0, ARCH_R * ARCH_R - (z_tie - ARCH_SPRING) ** 2))
            x_l, x_r = acx - dx_tie + 0.03, acx + dx_tie - 0.03
            _b(acx, yt, z_tie, x_r - x_l, 0.07, 0.07, 'iron')
            n_tr = 6
            for i in range(n_tr):
                tx0 = x_l + i * (x_r - x_l) / n_tr
                tx1 = x_l + (i + 1) * (x_r - x_l) / n_tr
                tz0 = ARCH_SPRING + math.sqrt(
                    max(0.0, ARCH_R * ARCH_R - (tx0 - acx) ** 2)) - 0.04
                tz1 = ARCH_SPRING + math.sqrt(
                    max(0.0, ARCH_R * ARCH_R - (tx1 - acx) ** 2)) - 0.04
                if tz0 > z_tie + 0.05 and tz1 > z_tie + 0.05:
                    beam_xz(tx0, z_tie, tx1, tz1, yt, 0.055, 0.045, 'iron')
                    beam_xz(tx0, tz0, tx1, z_tie, yt, 0.055, 0.045, 'iron')
                elif tz1 > z_tie + 0.05:
                    beam_xz(tx0, z_tie, tx1, tz1, yt, 0.055, 0.045, 'iron')
                elif tz0 > z_tie + 0.05:
                    beam_xz(tx0, tz0, tx1, z_tie, yt, 0.055, 0.045, 'iron')

    # Upper solid brick mass for Floors 2 and 3 (z=4.70..11.80)
    _b(0.0, FR_YC, 0.5 * (Z_F1_TOP + Z_F3_TOP),
       FR_X1 - FR_X0, depth, Z_F3_TOP - Z_F1_TOP, 'brick')

    # Continuous ivory horizontal belt courses & stepped eave cornice
    _b(0.0, FR_YC, 4.78, FR_X1 - FR_X0 + 0.34, depth + 0.34, 0.25, 'ivory')
    _b(0.0, FR_YC, 8.32, FR_X1 - FR_X0 + 0.34, depth + 0.34, 0.25, 'ivory')
    _b(0.0, FR_YC, 11.58, FR_X1 - FR_X0 + 0.44, depth + 0.44, 0.20, 'ivory')
    _b(0.0, FR_YC, 11.78, FR_X1 - FR_X0 + 0.64, depth + 0.64, 0.22, 'ivory')

    # Corner quoins at exposed front range ends
    quoins_corner(FR_X0, FR_Y0, -1.0, -1.0, Z_PLINTH, 11.48)
    quoins_corner(FR_X0, FR_Y1, -1.0, 1.0, Z_PLINTH, 11.48)
    quoins_corner(FR_X1, FR_Y1, 1.0, 1.0, Z_F2_TOP + 0.12, 11.48)

    # Front (-Y) 6-bay windows: F2 arched, F3 rectangular
    for wx in FR_WIN_X:
        arched_window(wx, FR_Y0, 5.25, 1.32, 1.65, '-Y')
        rect_window(wx, FR_Y0, 8.95, 1.32, 1.98, '-Y')

    # Narrow far-left end bay (x=-16.1, left of clock tower)
    arched_window(-16.10, FR_Y0, 1.25, 0.90, 1.72, '-Y')
    arched_window(-16.10, FR_Y0, 5.25, 0.90, 1.65, '-Y')
    rect_window(-16.10, FR_Y0, 8.95, 0.90, 1.98, '-Y')

    # Courtyard (+Y) 6-bay windows: F2 arched, F3 rectangular
    for i, wx in enumerate(FR_BACK_WIN_X):
        w_sz = 1.18 if i == 5 else 1.32
        arched_window(wx, FR_Y1, 5.25, w_sz, 1.65, '+Y')
        rect_window(wx, FR_Y1, 8.95, w_sz, 1.98, '+Y')

    # Side end wall windows on front range (-X and +X, y=-8.0)
    arched_window(FR_X0, -8.0, 1.25, 1.32, 1.75, '-X')
    rect_window(FR_X0, -8.0, 5.25, 1.32, 1.98, '-X')
    rect_window(FR_X0, -8.0, 8.95, 1.32, 1.98, '-X')

    arched_window(FR_X1, -7.2, 1.25, 1.32, 1.75, '+X')
    rect_window(FR_X1, -7.2, 5.25, 1.32, 1.98, '+X')
    rect_window(FR_X1, -7.2, 8.95, 1.32, 1.98, '+X')

    # Two front balconies (Floor 2 level, symmetric around Arch 2)
    balcony_along_x(-9.10, -4.10, FR_Y0, -1.0, 1.15, 4.68, rail_h=1.02)
    balcony_along_x(1.80, 6.80, FR_Y0, -1.0, 1.15, 4.68, rail_h=1.02)

    # Front range slate gable roof (eaves y=-12.35, -3.65; ridge y=-8.0)
    ry0 = FR_Y0 - EAVE_OV
    ry1 = FR_Y1 + EAVE_OV
    rx0 = FR_X0 - EAVE_OV
    rx1 = FR_X1 + EAVE_OV
    rw = rx1 - rx0
    rxc = 0.5 * (rx0 + rx1)

    beam_yz(rxc, ry0, Z_F3_TOP, FR_YC, Z_FR_RIDGE, rw, 0.28, 'slate')
    beam_yz(rxc, FR_YC, Z_FR_RIDGE, ry1, Z_F3_TOP, rw, 0.28, 'slate')

    # Copper eave gutters/flashing strips
    _b(rxc, ry0 - 0.04, Z_F3_TOP + 0.02, rw, 0.16, 0.22, 'copper')
    _b(rxc, ry1 + 0.04, Z_F3_TOP + 0.02, rw, 0.16, 0.22, 'copper')

    # Copper ridge cap (stops cleanly at Rotunda dome intersection)
    _b(-3.45, FR_YC, Z_FR_RIDGE + 0.10, 27.80, 0.44, 0.26, 'copper')
    _b(16.65, FR_YC, Z_FR_RIDGE + 0.10, 1.40, 0.44, 0.26, 'copper')

    # Raised standing-seam ribs along roof slopes (skip behind Rotunda front)
    n_seams = 30
    for i in range(n_seams + 1):
        sx = rx0 + 0.35 + i * (rw - 0.70) / n_seams
        # Rear slope seams
        beam_yz(sx, FR_YC, Z_FR_RIDGE + 0.15, ry1, Z_F3_TOP + 0.15,
                0.08, 0.09, 'slate')
        # Front slope seams (skip region fully enveloped by Rotunda dome)
        if not (9.4 < sx < 16.4):
            beam_yz(sx, ry0, Z_F3_TOP + 0.15, FR_YC, Z_FR_RIDGE + 0.15,
                    0.08, 0.09, 'slate')

    # End brick gable triangles + ivory rake trim on -X and +X ends
    gable_fill_x(FR_X0 + 0.18, FR_YC, 0.36, 4.0, Z_F3_TOP, Z_FR_RIDGE - 0.05)
    gable_fill_x(FR_X1 - 0.18, FR_YC, 0.36, 4.0, Z_F3_TOP, Z_FR_RIDGE - 0.05)
    for gx in (FR_X0 - 0.06, FR_X1 + 0.06):
        beam_yz(gx, ry0 + 0.05, Z_F3_TOP - 0.08, FR_YC, Z_FR_RIDGE - 0.10,
                0.18, 0.16, 'ivory')
        beam_yz(gx, FR_YC, Z_FR_RIDGE - 0.10, ry1 - 0.05, Z_F3_TOP - 0.08,
                0.18, 0.16, 'ivory')

    # Three front copper-roofed dormers centered directly over the 3 arches
    for dcx in ARCH_CENTERS:
        dw = 2.20
        dy0 = -11.55
        dy1 = -8.40
        dd = dy1 - dy0
        dyc = 0.5 * (dy0 + dy1)
        dz0 = 12.10
        dz_eave = 14.12
        dz_peak = 15.05
        # Dormer brick body & cheeks
        _b(dcx, dyc, 0.5 * (dz0 + dz_eave), dw, dd, dz_eave - dz0, 'brick')
        # Front gable brick triangle
        gable_fill_y(dcx, dy0 + 0.14, 0.28, 0.5 * dw, dz_eave, dz_peak,
                     m='brick', slices=10)
        # Copper pitched roof slabs + ridge
        beam_xz(dcx - 0.5 * dw - 0.22, dz_eave - 0.05, dcx, dz_peak + 0.05,
                dyc - 0.04, dd + 0.38, 0.16, 'copper')
        beam_xz(dcx, dz_peak + 0.05, dcx + 0.5 * dw + 0.22, dz_eave - 0.05,
                dyc - 0.04, dd + 0.38, 0.16, 'copper')
        _b(dcx, dyc - 0.04, dz_peak + 0.12, 0.20, dd + 0.40, 0.14, 'copper')
        # Ivory pediment rake trim & horizontal cornice
        _b(dcx, dy0 - 0.08, dz_eave, dw + 0.26, 0.18, 0.12, 'ivory')
        beam_xz(dcx - 0.5 * dw - 0.18, dz_eave - 0.06, dcx, dz_peak - 0.02,
                dy0 - 0.08, 0.16, 0.12, 'ivory')
        beam_xz(dcx, dz_peak - 0.02, dcx + 0.5 * dw + 0.18, dz_eave - 0.06,
                dy0 - 0.08, 0.16, 0.12, 'ivory')
        # Dormer rectangular window with ivory frame + mullions
        _b(dcx, dy0 - 0.035, 13.18, 1.24, 0.05, 1.28, 'glass')
        _b(dcx, dy0 - 0.07, 13.18, 0.06, 0.07, 1.28, 'ivory')
        _b(dcx, dy0 - 0.07, 13.22, 1.24, 0.07, 0.06, 'ivory')
        _b(dcx - 0.68, dy0 - 0.07, 13.18, 0.12, 0.10, 1.28, 'ivory')
        _b(dcx + 0.68, dy0 - 0.07, 13.18, 0.12, 0.10, 1.28, 'ivory')
        _b(dcx, dy0 - 0.09, 13.88, 1.50, 0.14, 0.12, 'ivory')
        _b(dcx, dy0 - 0.12, 12.48, 1.56, 0.20, 0.14, 'ivory')


# ---------------------------------------------------------------------------
# 2. Clock Tower (x=-15.2..-9.4, y=-15.4..-9.6, total height 33.84m exact)
# ---------------------------------------------------------------------------
def build_clock_face(fcx, fcy, fcz, face, r_bezel=1.78, r_dial=1.58):
    """Detailed circular clock with gold bezel, dark iron dial, 12 gold ticks,
    center hub and classic 10:10 gold hands."""
    n_disc = 16
    slab_w = 2.0 * r_dial * math.sin(math.pi / n_disc) * 1.12
    bez_w = 2.0 * r_bezel * math.sin(math.pi / n_disc) * 1.14
    thick_b = 0.08
    thick_d = 0.09
    out_b = 0.055
    out_d = 0.085
    out_t = 0.125
    out_h = 0.145

    if face == '-Y' or face == '+Y':
        sn = -1.0 if face == '-Y' else 1.0
        # Gold bezel backing disc
        for k in range(n_disc // 2):
            ang = k * (180.0 / (n_disc // 2))
            _b(fcx, fcy + sn * out_b, fcz, bez_w, thick_b, 2.0 * r_bezel,
               'gold', ry=ang)
        # Dark iron dial disc
        for k in range(n_disc // 2):
            ang = k * (180.0 / (n_disc // 2))
            _b(fcx, fcy + sn * out_d, fcz, slab_w, thick_d, 2.0 * r_dial,
               'iron', ry=ang)
        # 12 gold hour ticks
        for h in range(12):
            ang_d = h * 30.0
            ang_r = math.radians(ang_d)
            r_tk = r_dial - 0.18
            tk_len = 0.28 if h % 3 == 0 else 0.20
            tk_w = 0.11 if h % 3 == 0 else 0.065
            tx = fcx + r_tk * math.sin(ang_r)
            tz = fcz + r_tk * math.cos(ang_r)
            _b(tx, fcy + sn * out_t, tz, tk_w, 0.06, tk_len, 'gold', ry=ang_d)
        # Hour hand (~10 o'clock) & minute hand (~2 o'clock)
        hx0, hz0 = fcx, fcz
        # Clockwise from 12 looking at face: for -Y (+X is right)
        right_s = -sn
        h_ang = math.radians(-58.0)
        m_ang = math.radians(62.0)
        beam_xz(hx0, hz0,
                hx0 + right_s * 0.96 * math.sin(h_ang),
                hz0 + 0.96 * math.cos(h_ang),
                fcy + sn * out_h, 0.07, 0.13, 'gold')
        beam_xz(hx0, hz0,
                hx0 + right_s * 1.32 * math.sin(m_ang),
                hz0 + 1.32 * math.cos(m_ang),
                fcy + sn * (out_h + 0.025), 0.07, 0.095, 'gold')
        # Center gold hub
        _b(fcx, fcy + sn * (out_h + 0.04), fcz, 0.22, 0.10, 0.22, 'gold')
        # Decorative gold top/bottom corner accents framing dial
        for sx in (-1.0, 1.0):
            for sz in (-1.0, 1.0):
                _b(fcx + sx * 1.98, fcy + sn * 0.06, fcz + sz * 1.62,
                   0.26, 0.10, 0.26, 'gold')
    else:
        sn = -1.0 if face == '-X' else 1.0
        for k in range(n_disc // 2):
            ang = k * (180.0 / (n_disc // 2))
            _b(fcx + sn * out_b, fcy, fcz, thick_b, bez_w, 2.0 * r_bezel,
               'gold', rx=ang)
        for k in range(n_disc // 2):
            ang = k * (180.0 / (n_disc // 2))
            _b(fcx + sn * out_d, fcy, fcz, thick_d, slab_w, 2.0 * r_dial,
               'iron', rx=ang)
        for h in range(12):
            ang_d = h * 30.0
            ang_r = math.radians(ang_d)
            r_tk = r_dial - 0.18
            tk_len = 0.28 if h % 3 == 0 else 0.20
            tk_w = 0.11 if h % 3 == 0 else 0.065
            ty = fcy + r_tk * math.sin(ang_r)
            tz = fcz + r_tk * math.cos(ang_r)
            _b(fcx + sn * out_t, ty, tz, 0.06, tk_w, tk_len, 'gold', rx=-ang_d)
        right_s = sn
        h_ang = math.radians(-58.0)
        m_ang = math.radians(62.0)
        beam_yz(fcx + sn * out_h,
                fcy, fcz,
                fcy + right_s * 0.96 * math.sin(h_ang),
                fcz + 0.96 * math.cos(h_ang),
                0.07, 0.13, 'gold')
        beam_yz(fcx + sn * (out_h + 0.025),
                fcy, fcz,
                fcy + right_s * 1.32 * math.sin(m_ang),
                fcz + 1.32 * math.cos(m_ang),
                0.07, 0.095, 'gold')
        _b(fcx + sn * (out_h + 0.04), fcy, fcz, 0.10, 0.22, 0.22, 'gold')
        for sy in (-1.0, 1.0):
            for sz in (-1.0, 1.0):
                _b(fcx + sn * 0.06, fcy + sy * 1.98, fcz + sz * 1.62,
                   0.10, 0.26, 0.26, 'gold')


def build_clock_tower():
    # Stone plinth + full brick shaft up to belfry deck (z=0..20.22)
    _b(T_CX, T_CY, 0.5 * Z_PLINTH, T_W + 0.26, T_D + 0.26, Z_PLINTH, 'stone')
    _b(T_CX, T_CY, 0.5 * (Z_PLINTH + 20.00), T_W, T_D, 20.00 - Z_PLINTH, 'brick')

    # Horizontal ivory belt courses aligned with front range floors + clock base
    for zb, bh, pr in ((4.78, 0.26, 0.36), (8.32, 0.26, 0.36),
                       (11.78, 0.28, 0.44), (15.72, 0.30, 0.46)):
        _b(T_CX, T_CY, zb, T_W + pr, T_D + pr, bh, 'ivory')

    # Corner quoins on all 4 vertical edges from plinth to clock cornice
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            cx = T_CX + sx * 0.5 * T_W
            cy = T_CY + sy * 0.5 * T_D
            quoins_corner(cx, cy, sx, sy, Z_PLINTH, 19.72)

    # Four stories of paired arched windows on -Y front face
    floor_sills = [1.22, 5.25, 8.90, 12.40]
    floor_heights = [1.78, 1.65, 1.56, 1.72]
    for z_sill, h_r in zip(floor_sills, floor_heights):
        for dx in (-1.22, 1.22):
            arched_window(T_CX + dx, T_Y0, z_sill, 1.24, h_r, '-Y')
        # Single arched window on exposed front-projecting -X and +X faces
        arched_window(T_X0, -13.70, z_sill, 1.28, h_r, '-X')
        arched_window(T_X1, -13.70, z_sill, 1.28, h_r, '+X')

    # Clock stage top gold frieze + ivory cornice + slate belfry floor deck
    _b(T_CX, T_CY, 19.86, T_W + 0.20, T_D + 0.20, 0.16, 'gold')
    _b(T_CX, T_CY, 20.08, T_W + 0.60, T_D + 0.60, 0.26, 'ivory')
    _b(T_CX, T_CY, 20.32, T_W + 0.84, T_D + 0.84, 0.22, 'slate')

    # Four detailed clock faces on all cardinal sides
    z_clk = 18.00
    build_clock_face(T_CX, T_Y0, z_clk, '-Y')
    build_clock_face(T_CX, T_Y1, z_clk, '+Y')
    build_clock_face(T_X0, T_CY, z_clk, '-X')
    build_clock_face(T_X1, T_CY, z_clk, '+X')

    # Open belfry stage (z=20.43..23.08)
    z_bf0 = 20.43
    z_bf1 = 23.08
    rail_top = z_bf0 + 0.92
    # Iron balustrade around outer perimeter of belfry deck
    rh = 3.12
    for sn in (-1.0, 1.0):
        # X-running rails
        _b(T_CX, T_CY + sn * rh, rail_top, 2.0 * rh + 0.08, 0.08, 0.07, 'iron')
        _b(T_CX, T_CY + sn * rh, z_bf0 + 0.10, 2.0 * rh + 0.08, 0.07, 0.06, 'iron')
        # Y-running rails
        _b(T_CX + sn * rh, T_CY, rail_top, 0.08, 2.0 * rh + 0.08, 0.07, 'iron')
        _b(T_CX + sn * rh, T_CY, z_bf0 + 0.10, 0.07, 2.0 * rh + 0.08, 0.06, 'iron')
        for k in range(25):
            off = -rh + k * (2.0 * rh) / 24.0
            bw = 0.09 if (k == 0 or k == 24) else 0.044
            _b(T_CX + off, T_CY + sn * rh, 0.5 * (z_bf0 + 0.10 + rail_top),
               bw, bw, rail_top - z_bf0 - 0.10, 'iron')
            if 0 < k < 24:
                _b(T_CX + sn * rh, T_CY + off, 0.5 * (z_bf0 + 0.10 + rail_top),
                   bw, bw, rail_top - z_bf0 - 0.10, 'iron')

    # Four ivory corner piers (leaving real open voids through belfry!)
    bp_off = 2.20
    bp_sz = 1.00
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            _b(T_CX + sx * bp_off, T_CY + sy * bp_off, 0.5 * (z_bf0 + z_bf1),
               bp_sz, bp_sz, z_bf1 - z_bf0, 'ivory')
            _b(T_CX + sx * bp_off, T_CY + sy * bp_off, 21.74,
               bp_sz + 0.14, bp_sz + 0.14, 0.16, 'ivory')

    # Segmental ivory arch spandrels on all 4 sides of belfry
    hw = 1.70
    z_sp = 21.75
    arch_rise = 0.90
    z_cr = z_sp + arch_rise
    n_sl = 10
    sdz = arch_rise / n_sl
    for sn in (-1.0, 1.0):
        # Lintel across top
        _b(T_CX, T_CY + sn * bp_off, 0.5 * (z_cr + z_bf1),
           5.44, 0.52, z_bf1 - z_cr, 'ivory')
        _b(T_CX + sn * bp_off, T_CY, 0.5 * (z_cr + z_bf1),
           0.52, 5.44, z_bf1 - z_cr, 'ivory')
        for i in range(n_sl):
            zb = z_sp + i * sdz
            zc = zb + 0.5 * sdz
            v = (zb - z_sp) / arch_rise
            uo = hw * math.sqrt(max(0.0, 1.0 - v * v))
            sw = hw - uo
            if sw > 0.03:
                for side in (-1.0, 1.0):
                    _b(T_CX + side * (uo + 0.5 * sw), T_CY + sn * bp_off, zc,
                       sw, 0.50, sdz + 0.015, 'ivory')
                    _b(T_CX + sn * bp_off, T_CY + side * (uo + 0.5 * sw), zc,
                       0.50, sw, sdz + 0.015, 'ivory')

    # Belfry inner hanging support cross-beam (hidden inside upper lintel)
    _b(T_CX, T_CY, 22.88, 4.40, 0.22, 0.20, 'wood')

    # Hanging gold bell inside the open belfry
    bell_tiers = [
        (20.96, 0.96, 0.78, 0.22),
        (21.18, 0.78, 0.62, 0.26),
        (21.44, 0.62, 0.52, 0.34),
        (21.78, 0.52, 0.44, 0.34),
        (22.12, 0.44, 0.26, 0.24),
        (22.36, 0.26, 0.14, 0.16),
    ]
    for zb, r0, r1, h in bell_tiers:
        _d(T_CX, T_CY, zb + 0.5 * h, r0, r1, h, 24, 'gold')
    # Bell yoke + clapper
    _d(T_CX, T_CY, 22.68, 0.08, 0.08, 0.44, 10, 'iron')
    _d(T_CX, T_CY, 20.88, 0.12, 0.06, 0.20, 12, 'gold')

    # Slate eave cornice rim + flared square copper skirt roof
    _d(T_CX, T_CY, 23.10, 5.18, 5.18, 0.22, 4, 'slate', phase=45.0)
    _d(T_CX, T_CY, 23.50, 5.12, 4.30, 0.58, 4, 'copper', phase=45.0)
    _d(T_CX, T_CY, 24.40, 4.30, 2.88, 1.22, 4, 'copper', phase=45.0)

    # Octagonal ivory drum + slate cornice cap
    _d(T_CX, T_CY, 25.06, 2.22, 2.22, 0.14, 8, 'slate', phase=22.5)
    _d(T_CX, T_CY, 25.74, 2.04, 2.04, 1.24, 8, 'ivory', phase=22.5)
    _d(T_CX, T_CY, 26.47, 2.22, 2.30, 0.24, 8, 'slate', phase=22.5)

    # Tall octagonal flared copper spire
    _d(T_CX, T_CY, 27.14, 2.20, 1.60, 1.12, 8, 'copper', phase=22.5)
    _d(T_CX, T_CY, 29.70, 1.60, 0.14, 4.00, 8, 'copper', phase=22.5)

    # Gold finial collar + orb + iron flagpole + gold tip at Z=33.84 exact
    _d(T_CX, T_CY, 31.76, 0.34, 0.20, 0.22, 14, 'gold')
    _d(T_CX, T_CY, 31.94, 0.20, 0.28, 0.14, 14, 'gold')
    _d(T_CX, T_CY, 32.08, 0.28, 0.20, 0.14, 14, 'gold')
    _d(T_CX, T_CY, 32.20, 0.20, 0.09, 0.10, 14, 'gold')
    _d(T_CX, T_CY, 32.98, 0.062, 0.050, 1.56, 10, 'iron')
    _d(T_CX, T_CY, 33.79, 0.088, 0.022, 0.10, 10, 'gold')  # top = 33.84 exact

    # Red flag waving toward +X
    _b(T_CX + 0.78, T_CY, 33.33, 1.46, 0.06, 0.58, 'red')
    _b(T_CX + 0.07, T_CY, 33.58, 0.10, 0.10, 0.06, 'gold')
    _b(T_CX + 0.07, T_CY, 33.08, 0.10, 0.10, 0.06, 'gold')


# ---------------------------------------------------------------------------
# 3. Rotunda (xc=13.0, yc=-11.5, r=4.05, 3 floors + copper dome + lantern)
# ---------------------------------------------------------------------------
def build_rotunda():
    # Stone plinth + water table
    _d(R_CX, R_CY, 0.5 * Z_PLINTH, R_WALL + 0.18, R_WALL + 0.18,
       Z_PLINTH, 32, 'stone')
    _d(R_CX, R_CY, Z_PLINTH + 0.08, R_WALL + 0.14, R_WALL + 0.06,
       0.16, 32, 'ivory')

    # Main 3-story brick cylinder
    _d(R_CX, R_CY, 0.5 * (Z_PLINTH + Z_F3_TOP), R_WALL, R_WALL,
       Z_F3_TOP - Z_PLINTH, 32, 'brick')

    # Ivory belt courses & crown cornice + slate rim
    for zb, bh, dr in ((4.78, 0.25, 0.17), (8.32, 0.25, 0.17),
                       (11.62, 0.24, 0.24)):
        _d(R_CX, R_CY, zb, R_WALL + dr, R_WALL + dr, bh, 32, 'ivory')
    _d(R_CX, R_CY, 11.98, R_WALL + 0.44, R_WALL + 0.48, 0.30, 32, 'slate')

    # Exposed curved arched windows (6 bays across front 180 deg, all 3 floors)
    angles = [-165.0, -135.0, -105.0, -75.0, -45.0, -15.0]
    for z_sill, h_r in ((1.22, 1.76), (5.25, 1.65), (8.90, 1.56)):
        for ang in angles:
            cyl_arched_window(R_CX, R_CY, R_WALL, ang, z_sill, 1.12, h_r)

    # Smooth 18-tier curved copper dome
    n_tiers = 18
    for i in range(n_tiers):
        t0 = i / n_tiers
        t1 = (i + 1) / n_tiers
        if t1 > 0.985:
            t1 = 0.985
        r0 = R_DOME * (math.cos(t0 * math.pi * 0.5) ** 0.88)
        r1 = R_DOME * (math.cos(t1 * math.pi * 0.5) ** 0.88)
        z0 = R_DOME_BASE + R_DOME_H * math.sin(t0 * math.pi * 0.5)
        z1 = R_DOME_BASE + R_DOME_H * math.sin(t1 * math.pi * 0.5)
        _d(R_CX, R_CY, 0.5 * (z0 + z1), max(0.08, r0), max(0.06, r1),
           z1 - z0 + 0.015, 32, 'copper')

    # Lantern / cupola on top of dome
    z_lb = R_DOME_BASE + R_DOME_H - 0.12
    _d(R_CX, R_CY, z_lb + 0.16, 1.06, 1.06, 0.32, 16, 'gold')
    _d(R_CX, R_CY, z_lb + 0.78, 0.88, 0.88, 0.96, 12, 'slate')
    # Fine lantern ribs & glazing accents
    for k in range(6):
        th = math.radians(k * 60.0)
        rx = R_CX + 0.86 * math.cos(th)
        ry = R_CY + 0.86 * math.sin(th)
        _b(rx, ry, z_lb + 0.78, 0.08, 0.34, 0.56, 'glass', rz=k * 60.0)
    _d(R_CX, R_CY, z_lb + 1.32, 1.14, 1.18, 0.14, 12, 'slate')
    _d(R_CX, R_CY, z_lb + 1.76, 1.14, 0.14, 0.76, 12, 'slate')
    # Gold orb finial
    _d(R_CX, R_CY, z_lb + 2.22, 0.18, 0.22, 0.16, 12, 'gold')
    _d(R_CX, R_CY, z_lb + 2.40, 0.22, 0.05, 0.22, 12, 'gold')


# ---------------------------------------------------------------------------
# 4. West Wing (long, 3-story, x=-17.0..-8.6, y=-4.0..14.0)
# ---------------------------------------------------------------------------
def build_west_wing():
    w = WW_X1 - WW_X0
    d = WW_Y1 - WW_Y0
    yc = 0.5 * (WW_Y0 + WW_Y1)

    _b(WW_CX, yc, 0.5 * Z_PLINTH, w + 0.22, d + 0.22, Z_PLINTH, 'stone')
    _b(WW_CX, yc, 0.5 * (Z_PLINTH + Z_F3_TOP), w, d, Z_F3_TOP - Z_PLINTH, 'brick')

    # Ivory belt courses & crown cornice
    _b(WW_CX, yc, 4.78, w + 0.34, d + 0.34, 0.25, 'ivory')
    _b(WW_CX, yc, 8.32, w + 0.34, d + 0.34, 0.25, 'ivory')
    _b(WW_CX, yc, 11.58, w + 0.44, d + 0.44, 0.20, 'ivory')
    _b(WW_CX, yc, 11.78, w + 0.64, d + 0.64, 0.22, 'ivory')

    # Corner quoins at north end of West wing
    quoins_corner(WW_X0, WW_Y1, -1.0, 1.0, Z_PLINTH, 11.48)
    quoins_corner(WW_X1, WW_Y1, 1.0, 1.0, Z_PLINTH, 11.48)

    # 5 window bays along outer (-X) and courtyard (+X) walls
    bay_y = [-1.8, 1.6, 5.0, 8.4, 11.8]
    for by in bay_y:
        arched_window(WW_X0, by, 1.25, 1.32, 1.75, '-X')
        rect_window(WW_X0, by, 5.25, 1.32, 1.98, '-X')
        rect_window(WW_X0, by, 8.95, 1.32, 1.98, '-X')
        # Inner courtyard wall (skip bridge mouth on Floor 2 at y=1.6)
        arched_window(WW_X1, by, 1.25, 1.32, 1.75, '+X')
        if abs(by - 1.6) > 1.0:
            rect_window(WW_X1, by, 5.25, 1.32, 1.98, '+X')
        rect_window(WW_X1, by, 8.95, 1.32, 1.98, '+X')

    # 3 equal window bays across north (+Y) gable end
    for bx in (-15.0, -12.8, -10.6):
        arched_window(bx, WW_Y1, 1.25, 1.28, 1.75, '+Y')
        rect_window(bx, WW_Y1, 5.25, 1.28, 1.98, '+Y')
        rect_window(bx, WW_Y1, 8.95, 1.28, 1.98, '+Y')

    # Two courtyard balconies on inner (+X) face flanking the glass bridge
    balcony_along_y(WW_X1, 1.0, -3.45, 0.70, 1.15, 4.68, rail_h=1.02)
    balcony_along_y(WW_X1, 1.0, 4.55, 11.75, 1.15, 4.68, rail_h=1.02)

    # Slate gable roof meeting front range ridge seamlessly at y=-8.0
    rx0 = WW_X0 - EAVE_OV
    rx1 = WW_X1 + EAVE_OV
    ry0 = FR_YC
    ry1 = WW_Y1 + EAVE_OV
    rl = ry1 - ry0
    ryc = 0.5 * (ry0 + ry1)

    beam_xz(rx0, Z_F3_TOP, WW_CX, Z_FR_RIDGE, ryc, rl, 0.28, 'slate')
    beam_xz(WW_CX, Z_FR_RIDGE, rx1, Z_F3_TOP, ryc, rl, 0.28, 'slate')
    _b(WW_CX, ryc, Z_FR_RIDGE + 0.10, 0.44, rl, 0.26, 'copper')
    _b(rx0 - 0.04, ryc, Z_F3_TOP + 0.02, 0.16, rl, 0.22, 'copper')
    _b(rx1 + 0.04, ryc, Z_F3_TOP + 0.02, 0.16, rl, 0.22, 'copper')

    # Standing seams perpendicular to ridge
    n_seams = 19
    for i in range(n_seams + 1):
        sy = ry0 + 0.35 + i * (rl - 0.70) / n_seams
        beam_xz(rx0, Z_F3_TOP + 0.15, WW_CX, Z_FR_RIDGE + 0.15,
                sy, 0.08, 0.09, 'slate')
        beam_xz(WW_CX, Z_FR_RIDGE + 0.15, rx1, Z_F3_TOP + 0.15,
                sy, 0.08, 0.09, 'slate')

    # North (+Y) brick gable triangle + ivory rake trim
    gable_fill_y(WW_CX, WW_Y1 - 0.18, 0.36, 0.5 * w, Z_F3_TOP, Z_FR_RIDGE - 0.05)
    beam_xz(rx0 + 0.05, Z_F3_TOP - 0.08, WW_CX, Z_FR_RIDGE - 0.10,
            WW_Y1 + 0.06, 0.18, 0.16, 'ivory')
    beam_xz(WW_CX, Z_FR_RIDGE - 0.10, rx1 - 0.05, Z_F3_TOP - 0.08,
            WW_Y1 + 0.06, 0.18, 0.16, 'ivory')

    # Two brick chimneys with ivory caps on courtyard (+X) slope
    chimney(-11.40, -1.20, 13.0, 17.55, w=1.08, d=1.12)
    chimney(-11.40, 10.10, 13.0, 17.55, w=1.08, d=1.12)


# ---------------------------------------------------------------------------
# 5. East Wing (short, 2-story, x=8.6..17.0, y=-4.0..8.0)
# ---------------------------------------------------------------------------
def build_east_wing():
    w = EW_X1 - EW_X0
    d = EW_Y1 - EW_Y0
    yc = 0.5 * (EW_Y0 + EW_Y1)

    _b(EW_CX, yc, 0.5 * Z_PLINTH, w + 0.22, d + 0.22, Z_PLINTH, 'stone')
    _b(EW_CX, yc, 0.5 * (Z_PLINTH + Z_F2_TOP), w, d, Z_F2_TOP - Z_PLINTH, 'brick')

    # Ivory belt course & 2nd-floor eave cornice
    _b(EW_CX, yc, 4.78, w + 0.34, d + 0.34, 0.25, 'ivory')
    _b(EW_CX, yc, 8.12, w + 0.44, d + 0.44, 0.20, 'ivory')
    _b(EW_CX, yc, 8.34, w + 0.64, d + 0.64, 0.22, 'ivory')

    # Corner quoins at north end of East wing
    quoins_corner(EW_X0, EW_Y1, -1.0, 1.0, Z_PLINTH, 8.02)
    quoins_corner(EW_X1, EW_Y1, 1.0, 1.0, Z_PLINTH, 8.02)

    # 4 window bays along outer (+X) wall
    for by in (-2.5, 0.5, 3.5, 6.5):
        arched_window(EW_X1, by, 1.25, 1.32, 1.75, '+X')
        rect_window(EW_X1, by, 5.25, 1.32, 1.98, '+X')

    # Inner courtyard (-X) wall windows & doorway at spiral stair landing
    for by in (-2.5, 0.5, 3.5):
        arched_window(EW_X0, by, 1.25, 1.32, 1.75, '-X')
    rect_window(EW_X0, -2.5, 5.25, 1.32, 1.98, '-X')
    # Wood-framed arched courtyard doorway near stair base
    _b(EW_X0 - 0.04, 6.15, 1.40, 0.08, 1.18, 2.20, 'wood')
    _b(EW_X0 - 0.08, 6.15 - 0.65, 1.40, 0.12, 0.13, 2.24, 'ivory')
    _b(EW_X0 - 0.08, 6.15 + 0.65, 1.40, 0.12, 0.13, 2.24, 'ivory')
    _b(EW_X0 - 0.09, 6.15, 2.58, 0.14, 1.48, 0.22, 'ivory')
    # Upper 2nd-floor doorway at spiral stair landing
    _b(EW_X0 - 0.04, 6.15, 5.95, 0.08, 1.10, 2.02, 'wood')
    _b(EW_X0 - 0.08, 6.15 - 0.61, 5.95, 0.12, 0.12, 2.06, 'ivory')
    _b(EW_X0 - 0.08, 6.15 + 0.61, 5.95, 0.12, 0.12, 2.06, 'ivory')
    _b(EW_X0 - 0.09, 6.15, 7.04, 0.14, 1.40, 0.20, 'ivory')

    # 3 equal window bays across north (+Y) gable end
    for bx in (10.6, 12.8, 15.0):
        arched_window(bx, EW_Y1, 1.25, 1.28, 1.75, '+Y')
        rect_window(bx, EW_Y1, 5.25, 1.28, 1.98, '+Y')

    # Slate gable roof stopping cleanly against front range rear wall y=-4.0
    rx0 = EW_X0 - EAVE_OV
    rx1 = EW_X1 + EAVE_OV
    ry0 = EW_Y0 - 0.08
    ry1 = EW_Y1 + EAVE_OV
    rl = ry1 - ry0
    ryc = 0.5 * (ry0 + ry1)

    beam_xz(rx0, Z_F2_TOP, EW_CX, EW_RIDGE, ryc, rl, 0.28, 'slate')
    beam_xz(EW_CX, EW_RIDGE, rx1, Z_F2_TOP, ryc, rl, 0.28, 'slate')
    _b(EW_CX, ryc, EW_RIDGE + 0.10, 0.44, rl, 0.26, 'copper')
    _b(rx0 - 0.04, ryc, Z_F2_TOP + 0.02, 0.16, rl, 0.22, 'copper')
    _b(rx1 + 0.04, ryc, Z_F2_TOP + 0.02, 0.16, rl, 0.22, 'copper')

    n_seams = 11
    for i in range(n_seams + 1):
        sy = ry0 + 0.35 + i * (rl - 0.70) / n_seams
        beam_xz(rx0, Z_F2_TOP + 0.15, EW_CX, EW_RIDGE + 0.15,
                sy, 0.08, 0.09, 'slate')
        beam_xz(EW_CX, EW_RIDGE + 0.15, rx1, Z_F2_TOP + 0.15,
                sy, 0.08, 0.09, 'slate')

    # North (+Y) brick gable triangle + ivory rake trim
    gable_fill_y(EW_CX, EW_Y1 - 0.18, 0.36, 0.5 * w, Z_F2_TOP, EW_RIDGE - 0.05)
    beam_xz(rx0 + 0.05, Z_F2_TOP - 0.08, EW_CX, EW_RIDGE - 0.10,
            EW_Y1 + 0.06, 0.18, 0.16, 'ivory')
    beam_xz(EW_CX, EW_RIDGE - 0.10, rx1 - 0.05, Z_F2_TOP - 0.08,
            EW_Y1 + 0.06, 0.18, 0.16, 'ivory')

    # Two brick chimneys with ivory caps on outer (+X) slope
    chimney(14.15, -1.60, 9.5, 14.20, w=1.08, d=1.12)
    chimney(14.15, 5.45, 9.5, 14.20, w=1.08, d=1.12)


# ---------------------------------------------------------------------------
# 6. Glass Barrel-Vaulted Bridge with Iron Truss & Copper Ribs
# ---------------------------------------------------------------------------
def build_glass_bridge():
    span = BR_X1 - BR_X0
    xc = 0.5 * (BR_X0 + BR_X1)
    bw = BR_Y1 - BR_Y0
    z_tr_bot = 4.08
    z_tr_top = 4.86

    # Bridge floor deck (iron girder base + stone walk surface)
    _b(xc, BR_YC, BR_DECK_Z - 0.09, span, bw, 0.18, 'iron')
    _b(xc, BR_YC, BR_DECK_Z + 0.02, span - 0.10, bw - 0.24, 0.05, 'stone')

    # Lower iron Warren/X-truss on both -Y and +Y faces
    n_bays = 12
    for sy in (BR_Y0 + 0.08, BR_Y1 - 0.08):
        _b(xc, sy, z_tr_top, span, 0.14, 0.12, 'iron')
        _b(xc, sy, z_tr_bot, span, 0.14, 0.12, 'iron')
        for i in range(n_bays + 1):
            bx = BR_X0 + i * span / n_bays
            _b(bx, sy, 0.5 * (z_tr_bot + z_tr_top), 0.10, 0.11,
               z_tr_top - z_tr_bot, 'iron')
            if i < n_bays:
                bx1 = BR_X0 + (i + 1) * span / n_bays
                beam_xz(bx, z_tr_bot, bx1, z_tr_top, sy, 0.08, 0.075, 'iron')
                beam_xz(bx, z_tr_top, bx1, z_tr_bot, sy, 0.08, 0.075, 'iron')

    # Cross-beams beneath bridge deck tying south and north trusses
    for i in range(n_bays + 1):
        bx = BR_X0 + i * span / n_bays
        _b(bx, BR_YC, z_tr_bot, 0.10, bw - 0.08, 0.10, 'iron')
        if i < n_bays:
            bx1 = BR_X0 + (i + 1) * span / n_bays
            beam_xy(bx, BR_Y0 + 0.10, bx1, BR_Y1 - 0.10, z_tr_bot,
                    0.06, 0.06, 'iron')

    # Pair of slender iron support columns near East wing / spiral stair
    for sy in (BR_Y0 + 0.16, BR_Y1 - 0.16):
        _b(6.55, sy, 2.05, 0.22, 0.22, 4.10, 'iron')
        _b(6.55, sy, 0.13, 0.38, 0.38, 0.26, 'stone')

    # Lower glazed sidewalls (z=4.98..6.80) with copper mullions & iron rails
    wall_h = BR_SPRING_Z - BR_DECK_Z
    wall_zc = 0.5 * (BR_DECK_Z + BR_SPRING_Z)
    for sy, sn in ((BR_Y0, -1.0), (BR_Y1, 1.0)):
        _b(xc, sy - sn * 0.06, wall_zc, span - 0.08, 0.06, wall_h, 'glass')
        # Copper eave cornice bar + iron horizontal guard rails
        _b(xc, sy - sn * 0.02, BR_SPRING_Z, span, 0.16, 0.14, 'copper')
        _b(xc, sy - sn * 0.02, BR_DECK_Z + 0.96, span, 0.09, 0.07, 'iron')
        _b(xc, sy - sn * 0.02, BR_DECK_Z + 0.08, span, 0.12, 0.10, 'copper')
        for i in range(n_bays + 1):
            bx = BR_X0 + i * span / n_bays
            _b(bx, sy - sn * 0.02, wall_zc, 0.11, 0.14, wall_h + 0.06, 'copper')

    # Curved semicircular glass barrel vault (radius = BR_HALF_W = 1.70)
    n_arc = 14
    r_v = BR_HALF_W - 0.04
    r_rib = BR_HALF_W + 0.03
    for k in range(n_arc):
        th0 = math.pi * k / n_arc
        th1 = math.pi * (k + 1) / n_arc
        y0 = BR_YC - r_v * math.cos(th0)
        z0 = BR_SPRING_Z + r_v * math.sin(th0)
        y1 = BR_YC - r_v * math.cos(th1)
        z1 = BR_SPRING_Z + r_v * math.sin(th1)
        beam_yz(xc, y0, z0, y1, z1, span - 0.06, 0.06, 'glass')

    # Raised copper arch ribs along vault matching sidewall mullions
    for i in range(n_bays + 1):
        bx = BR_X0 + i * span / n_bays
        rib_w = 0.16 if (i == 0 or i == n_bays) else 0.10
        for k in range(n_arc):
            th0 = math.pi * k / n_arc
            th1 = math.pi * (k + 1) / n_arc
            y0 = BR_YC - r_rib * math.cos(th0)
            z0 = BR_SPRING_Z + r_rib * math.sin(th0)
            y1 = BR_YC - r_rib * math.cos(th1)
            z1 = BR_SPRING_Z + r_rib * math.sin(th1)
            beam_yz(bx, y0, z0, y1, z1, rib_w, 0.11, 'copper')

    # Longitudinal copper ridge bar + two mid purlins along barrel vault
    _b(xc, BR_YC, BR_SPRING_Z + r_rib + 0.03, span, 0.14, 0.12, 'copper')
    for ang_d in (42.0, 138.0):
        ar = math.radians(ang_d)
        py = BR_YC - r_rib * math.cos(ar)
        pz = BR_SPRING_Z + r_rib * math.sin(ar)
        _b(xc, py, pz, span, 0.09, 0.09, 'copper', rx=ang_d - 90.0)


# ---------------------------------------------------------------------------
# 7. Exterior Spiral Stair (xc=6.85, yc=6.15, r=1.65, wood treads & handrail)
# ---------------------------------------------------------------------------
def build_spiral_stair():
    # Central iron newel column + base flange + finial cap
    _d(ST_CX, ST_CY, 2.95, 0.16, 0.16, 5.90, 14, 'iron')
    _d(ST_CX, ST_CY, 0.08, 0.30, 0.24, 0.16, 14, 'stone')
    _d(ST_CX, ST_CY, 5.96, 0.22, 0.12, 0.14, 14, 'iron')

    # 24 full-coverage spiral wood treads rising Z=0.20..4.82 (0 deg -> +360 deg)
    n_steps = 24
    z0, z1 = 0.20, 4.82
    ang_start = 10.0
    ang_sweep = 350.0
    r_rail = ST_R - 0.07
    rail_h = 0.94

    prev_rx, prev_ry, prev_rz = 0.0, 0.0, 0.0
    prev_sx, prev_sy, prev_sz = 0.0, 0.0, 0.0
    for i in range(n_steps):
        frac = i / (n_steps - 1)
        zt = z0 + frac * (z1 - z0)
        ang_d = ang_start + frac * ang_sweep
        ang_r = math.radians(ang_d)
        ca = math.cos(ang_r)
        sa = math.sin(ang_r)

        # 3 concentric overlapping wood wedge boxes (gap-free disc from above!)
        for rc, rl, wt in ((0.44, 0.62, 0.30), (0.94, 0.58, 0.45),
                           (1.40, 0.54, 0.60)):
            _b(ST_CX + rc * ca, ST_CY + rc * sa, zt,
               rl, wt, 0.09, 'wood', rz=ang_d)

        # Outer curved wood fascia / stringer edge
        ox = ST_CX + (ST_R - 0.02) * ca
        oy = ST_CY + (ST_R - 0.02) * sa
        _b(ox, oy, zt - 0.04, 0.08, 0.52, 0.24, 'wood', rz=ang_d)

        # Vertical outer baluster post
        bx = ST_CX + r_rail * ca
        by = ST_CY + r_rail * sa
        bz_top = zt + rail_h
        _b(bx, by, zt + 0.5 * rail_h, 0.065, 0.065, rail_h, 'wood')

        if i > 0:
            # Sloped continuous wood handrail + outer lower stringer ribbon
            beam_3d(prev_rx, prev_ry, prev_rz, bx, by, bz_top,
                    0.095, 0.085, 'wood')
            beam_3d(prev_sx, prev_sy, prev_sz, ox, oy, zt - 0.03,
                    0.09, 0.14, 'wood')

        prev_rx, prev_ry, prev_rz = bx, by, bz_top
        prev_sx, prev_sy, prev_sz = ox, oy, zt - 0.03

    # Upper landing connecting top tread smoothly to East wing door & bridge
    lx0, lx1 = 7.45, EW_X0 + 0.05
    ly0, ly1 = BR_Y1 - 0.05, 6.85
    lxc = 0.5 * (lx0 + lx1)
    lyc = 0.5 * (ly0 + ly1)
    lz = 4.86
    _b(lxc, lyc, lz, lx1 - lx0, ly1 - ly0, 0.14, 'wood')
    # Support post beneath outer corner of landing
    _b(lx0 + 0.08, ly1 - 0.08, 0.5 * lz, 0.14, 0.14, lz, 'iron')
    # Landing top guardrail along north (+Y) edge
    _b(lxc, ly1 - 0.06, lz + rail_h, lx1 - lx0, 0.08, 0.08, 'wood')
    for k in range(5):
        px = lx0 + 0.08 + k * (lx1 - lx0 - 0.16) / 4.0
        _b(px, ly1 - 0.06, lz + 0.5 * rail_h, 0.06, 0.06, rail_h, 'wood')
    # Guardrail connecting landing south edge toward bridge north wall
    _b(lx0 + 0.06, 0.5 * (ly0 + 5.20), lz + rail_h,
       0.08, 5.20 - ly0, 0.08, 'wood')
    for k in range(4):
        py = ly0 + 0.08 + k * (5.20 - ly0 - 0.12) / 3.0
        _b(lx0 + 0.06, py, lz + 0.5 * rail_h, 0.06, 0.06, rail_h, 'wood')


# ---------------------------------------------------------------------------
# Assemble entire Meridian Court complex
# ---------------------------------------------------------------------------
build_front_range()
build_clock_tower()
build_rotunda()
build_west_wing()
build_east_wing()
build_glass_bridge()
build_spiral_stair()

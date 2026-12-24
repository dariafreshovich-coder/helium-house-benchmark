# Meridian Court - court01.py
# Metres, Z=0 ground, front faces -Y, top view +Y up.
# Front range outer main walls: x=-17..17, y=-12..-4.
# Overall height including flagpole: 33.84 m.

PI = math.pi

# ---------------------------------------------------------------------------
# Safe primitive wrappers
# ---------------------------------------------------------------------------
def B(x, y, z, w, d, h, m, rx=0.0, ry=0.0, rz=0.0):
    box(float(x), float(y), float(z),
        max(0.005, float(w)), max(0.005, float(d)), max(0.005, float(h)),
        m, float(rx), float(ry), float(rz))

def D(x, y, z, r0, r1, h, n, m, phase=0.0):
    nn = int(n)
    if nn < 3:
        nn = 3
    elif nn > 64:
        nn = 64
    drum(float(x), float(y), float(z),
         max(0.005, float(r0)), max(0.005, float(r1)), max(0.005, float(h)),
         nn, m, float(phase))

def B_span(x0, x1, y0, y1, z0, z1, m):
    B(0.5 * (x0 + x1), 0.5 * (y0 + y1), 0.5 * (z0 + z1),
      abs(x1 - x0), abs(y1 - y0), abs(z1 - z0), m)

def B_seg(p0, p1, thick_y, thick_z, m):
    dx = p1[0] - p0[0]
    dy = p1[1] - p0[1]
    dz = p1[2] - p0[2]
    horiz = math.sqrt(dx * dx + dy * dy)
    length = math.sqrt(horiz * horiz + dz * dz)
    if length < 0.005:
        return
    pitch = math.degrees(math.atan2(dz, horiz))
    yaw = math.degrees(math.atan2(dy, dx))
    B(0.5 * (p0[0] + p1[0]), 0.5 * (p0[1] + p1[1]), 0.5 * (p0[2] + p1[2]),
      length, thick_y, thick_z, m, 0.0, -pitch, yaw)

# ---------------------------------------------------------------------------
# Wall-local placement helper
# Local axes when facing the wall from outside:
#   +u = viewer's right, +v = outward normal, +z = up
#   tilt rotates local +Z toward +u (clockwise looking at the wall)
# ---------------------------------------------------------------------------
def wall_box(cx, cy, face, u, v, z, uw, vt, h, m, tilt=0.0):
    if face == '-Y':
        B(cx + u, cy - v, z, uw, vt, h, m, 0.0, tilt, 0.0)
    elif face == '+Y':
        B(cx - u, cy + v, z, uw, vt, h, m, 0.0, -tilt, 0.0)
    elif face == '+X':
        B(cx + v, cy + u, z, vt, uw, h, m, -tilt, 0.0, 0.0)
    elif face == '-X':
        B(cx - v, cy - u, z, vt, uw, h, m, tilt, 0.0, 0.0)
    else:
        # Radial face angle in degrees from +X (0=+X, -90=-Y)
        ang = float(face)
        rad = math.radians(ang)
        ct = math.cos(rad)
        st = math.sin(rad)
        wx = cx + v * ct - u * st
        wy = cy + v * st + u * ct
        B(wx, wy, z, uw, vt, h, m, 0.0, tilt, ang + 90.0)

# ---------------------------------------------------------------------------
# Quoins, windows, balconies, chimneys, gables, roofs
# ---------------------------------------------------------------------------
def corner_quoins(qx, qy, sx, sy, z0, z1, step=0.38, h_stone=0.31,
                  long_len=0.68, short_len=0.38, proud=0.065):
    z = z0 + 0.5 * step
    row = 0
    while z + 0.5 * h_stone <= z1 + 0.04:
        hh = min(h_stone, z1 - (z - 0.5 * h_stone))
        if hh < 0.08:
            break
        zz = z - 0.5 * h_stone + 0.5 * hh
        if (row % 2) == 0:
            lx = long_len
            ly = short_len
        else:
            lx = short_len
            ly = long_len
        # X-running leg
        wx = lx + proud
        cx_x = qx + sx * (proud - 0.5 * wx)
        dy = proud + 0.06
        cy_x = qy + sy * (proud - 0.5 * dy)
        B(cx_x, cy_x, zz, wx, dy, hh, 'ivory')
        # Y-running leg
        wy = ly + proud
        cy_y = qy + sy * (proud - 0.5 * wy)
        dx = proud + 0.06
        cx_y = qx + sx * (proud - 0.5 * dx)
        B(cx_y, cy_y, zz, dx, wy, hh, 'ivory')
        z = z + step
        row = row + 1

def edge_quoins(cx, cy, face, u_edge, inward_sign, z0, z1,
                step=0.36, h_stone=0.29, long_len=0.46, short_len=0.26, proud=0.065):
    z = z0 + 0.5 * step
    row = 0
    while z - 0.5 * h_stone < z1 - 0.05:
        hh = min(h_stone, z1 - (z - 0.5 * h_stone))
        if hh < 0.08:
            break
        zz = z - 0.5 * h_stone + 0.5 * hh
        ln = long_len if (row % 2) == 0 else short_len
        uu = u_edge + inward_sign * (0.5 * ln - 0.01)
        wall_box(cx, cy, face, uu, 0.5 * proud, zz, ln + 0.02, proud + 0.08, hh, 'ivory')
        z = z + step
        row = row + 1

def arched_window(cx, cy, face, z_sill, w, h_rect, base_v=0.0):
    r = 0.5 * w
    z_spring = z_sill + h_rect
    # Glass rectangle
    wall_box(cx, cy, face, 0.0, base_v + 0.03, z_sill + 0.5 * h_rect,
             w, 0.06, h_rect + 0.02, 'glass')
    # Semicircular glass arch fill (horizontal slices)
    n_sl = 8
    for i in range(n_sl):
        dz0 = r * i / float(n_sl)
        dz1 = r * (i + 1) / float(n_sl)
        dzm = 0.5 * (dz0 + dz1)
        sw = 2.0 * math.sqrt(max(0.0, r * r - dzm * dzm))
        if sw < 0.04:
            sw = 0.04
        wall_box(cx, cy, face, 0.0, base_v + 0.03, z_spring + dzm,
                 sw, 0.06, (dz1 - dz0) + 0.012, 'glass')
    # Ivory sill
    wall_box(cx, cy, face, 0.0, base_v + 0.085, z_sill - 0.065,
             w + 0.34, 0.19, 0.13, 'ivory')
    # Ivory jambs
    jw = 0.12
    wall_box(cx, cy, face, -(r + 0.5 * jw - 0.01), base_v + 0.065,
             z_sill + 0.5 * h_rect, jw, 0.13, h_rect + 0.04, 'ivory')
    wall_box(cx, cy, face, (r + 0.5 * jw - 0.01), base_v + 0.065,
             z_sill + 0.5 * h_rect, jw, 0.13, h_rect + 0.04, 'ivory')
    # Ivory arch surround (13 segments)
    ra = r + 0.5 * jw - 0.005
    n_seg = 13
    seg_w = (PI * ra) / float(n_seg) + 0.045
    for i in range(n_seg):
        a_deg = 180.0 * (i + 0.5) / float(n_seg)
        a_rad = math.radians(a_deg)
        su = ra * math.cos(a_rad)
        sz = z_spring + ra * math.sin(a_rad)
        is_key = (i == n_seg // 2)
        rh = jw + (0.10 if is_key else 0.02)
        vt = 0.18 if is_key else 0.13
        wall_box(cx, cy, face, su, base_v + 0.5 * vt + 0.005, sz,
                 seg_w + (0.01 if is_key else 0.0), vt, rh, 'ivory', 90.0 - a_deg)
    # Cross mullions: vertical center + horizontal transom at springing + mid bar
    wall_box(cx, cy, face, 0.0, base_v + 0.062, z_sill + 0.5 * (h_rect + r) - 0.01,
             0.065, 0.075, h_rect + r - 0.02, 'ivory')
    wall_box(cx, cy, face, 0.0, base_v + 0.065, z_spring,
             w + 0.04, 0.08, 0.075, 'ivory')
    wall_box(cx, cy, face, 0.0, base_v + 0.060, z_sill + 0.5 * h_rect,
             w, 0.065, 0.05, 'ivory')

def rect_window(cx, cy, face, z_sill, w, h, base_v=0.0):
    r = 0.5 * w
    # Glass
    wall_box(cx, cy, face, 0.0, base_v + 0.03, z_sill + 0.5 * h,
             w, 0.06, h, 'glass')
    # Sill
    wall_box(cx, cy, face, 0.0, base_v + 0.085, z_sill - 0.065,
             w + 0.34, 0.19, 0.13, 'ivory')
    # Jambs
    jw = 0.12
    wall_box(cx, cy, face, -(r + 0.5 * jw - 0.01), base_v + 0.062,
             z_sill + 0.5 * h, jw, 0.125, h + 0.02, 'ivory')
    wall_box(cx, cy, face, (r + 0.5 * jw - 0.01), base_v + 0.062,
             z_sill + 0.5 * h, jw, 0.125, h + 0.02, 'ivory')
    # Lintel + subtle keystone
    wall_box(cx, cy, face, 0.0, base_v + 0.078, z_sill + h + 0.09,
             w + 0.34, 0.16, 0.18, 'ivory')
    wall_box(cx, cy, face, 0.0, base_v + 0.095, z_sill + h + 0.12,
             0.22, 0.18, 0.24, 'ivory')
    # Cross mullions
    wall_box(cx, cy, face, 0.0, base_v + 0.062, z_sill + 0.5 * h,
             0.065, 0.075, h, 'ivory')
    wall_box(cx, cy, face, 0.0, base_v + 0.062, z_sill + 0.54 * h,
             w, 0.075, 0.065, 'ivory')

def balcony(cx, cy, face, span_w, proj_d, z_top, n_corbels=5, rail_h=0.92):
    slab_h = 0.22
    z_slab = z_top - 0.5 * slab_h
    # Ivory slab
    wall_box(cx, cy, face, 0.0, 0.5 * proj_d, z_slab, span_w, proj_d + 0.08, slab_h, 'ivory')
    # Subtle lower moulding
    wall_box(cx, cy, face, 0.0, 0.44 * proj_d, z_top - slab_h - 0.05,
             span_w - 0.16, proj_d * 0.88 + 0.04, 0.10, 'ivory')
    # Corbel brackets underneath
    if n_corbels > 0:
        for i in range(n_corbels):
            if n_corbels == 1:
                u = 0.0
            else:
                u = -0.44 * span_w + 0.88 * span_w * i / float(n_corbels - 1)
            wall_box(cx, cy, face, u, 0.34 * proj_d, z_top - slab_h - 0.20,
                     0.18, 0.68 * proj_d, 0.26, 'ivory')
            wall_box(cx, cy, face, u, 0.18 * proj_d, z_top - slab_h - 0.40,
                     0.15, 0.36 * proj_d, 0.20, 'ivory')
    # Iron railings around 3 open sides
    r_z_bot = z_top + 0.10
    r_z_top = z_top + rail_h
    u_half = 0.5 * span_w - 0.08
    v_out = proj_d - 0.08
    # Front horizontal rails
    wall_box(cx, cy, face, 0.0, v_out, r_z_top, span_w - 0.08, 0.065, 0.065, 'iron')
    wall_box(cx, cy, face, 0.0, v_out, r_z_bot, span_w - 0.08, 0.055, 0.05, 'iron')
    # Front corner posts
    for su in (-u_half, u_half):
        wall_box(cx, cy, face, su, v_out, z_top + 0.5 * (rail_h + 0.08),
                 0.09, 0.09, rail_h + 0.08, 'iron')
        # Side rails
        wall_box(cx, cy, face, su, 0.5 * v_out, r_z_top, 0.065, v_out + 0.04, 0.065, 'iron')
        wall_box(cx, cy, face, su, 0.5 * v_out, r_z_bot, 0.055, v_out + 0.04, 0.05, 'iron')
    # Front balusters
    n_bal = int(round((2.0 * u_half) / 0.23))
    if n_bal < 4:
        n_bal = 4
    for i in range(1, n_bal):
        u = -u_half + (2.0 * u_half) * i / float(n_bal)
        wall_box(cx, cy, face, u, v_out, z_top + 0.5 * rail_h,
                 0.042, 0.042, rail_h, 'iron')
    # Side balusters
    n_sbal = max(2, int(round(v_out / 0.24)))
    for su in (-u_half, u_half):
        for i in range(1, n_sbal):
            vv = v_out * i / float(n_sbal)
            wall_box(cx, cy, face, su, vv, z_top + 0.5 * rail_h,
                     0.042, 0.042, rail_h, 'iron')

def chimney(x, y, z_bot, z_top, w=1.12, d=1.12):
    shaft_h = z_top - z_bot - 0.26
    B(x, y, z_bot + 0.5 * shaft_h, w, d, shaft_h, 'brick')
    B(x, y, z_top - 0.22, w + 0.14, d + 0.14, 0.12, 'brick')
    B(x, y, z_top - 0.08, w + 0.28, d + 0.28, 0.22, 'ivory')

def gable_triangle(cx, cy, face, half_span, z_eave, z_ridge, thick=0.44):
    # Horizontal ivory cornice molding under gable base
    wall_box(cx, cy, face, 0.0, 0.10, z_eave - 0.04,
             2.0 * half_span + 0.44, 0.24, 0.22, 'ivory')
    rise = z_ridge - z_eave
    n_sl = 22
    # Stepped brick triangle tucked slightly inside roof planes
    for i in range(n_sl):
        f0 = i / float(n_sl)
        f1 = (i + 1) / float(n_sl)
        fm = 0.5 * (f0 + f1)
        z0 = z_eave + f0 * rise
        z1 = z_eave + f1 * rise
        w = 2.0 * half_span * (1.0 - fm) - 0.12
        if w < 0.08:
            break
        wall_box(cx, cy, face, 0.0, -0.5 * thick + 0.02, 0.5 * (z0 + z1),
                 w, thick, (z1 - z0) + 0.015, 'brick')
    # Copper raking bargeboards along both sloped edges
    slope_len = math.sqrt(half_span * half_span + rise * rise) + 0.34
    ang = math.degrees(math.atan2(rise, half_span))
    for sgn in (-1.0, 1.0):
        uc = sgn * 0.5 * (half_span + 0.12)
        zc = z_eave + 0.5 * rise - 0.02
        wall_box(cx, cy, face, uc, 0.10, zc,
                 slope_len, 0.24, 0.22, 'copper', sgn * ang)

def standing_seams_y_slope(x0, x1, y_ridge, y_sign, half_run, z_eave, z_ridge,
                           eave_over, seam_step=1.12, skip_fn=None):
    # Roof runs in X, slopes down toward y_sign * Y
    rise = z_ridge - z_eave
    slope_ang = math.degrees(math.atan2(rise, half_run))
    run_full = half_run + eave_over
    z_tip = z_ridge - rise * (run_full / half_run)
    slope_len = math.sqrt(run_full * run_full + (z_ridge - z_tip) * (z_ridge - z_tip))
    # Normal offset upward from slab center
    nx = 0.0
    ny = y_sign * math.sin(math.radians(slope_ang))
    nz = math.cos(math.radians(slope_ang))
    ym = y_ridge + y_sign * 0.5 * run_full + ny * 0.12
    zm = 0.5 * (z_ridge + z_tip) + nz * 0.12
    rx = -y_sign * slope_ang
    x = x0 + 0.55
    while x < x1 - 0.25:
        if skip_fn is None or not skip_fn(x):
            B(x, ym, zm, 0.085, slope_len, 0.075, 'slate', rx, 0.0, 0.0)
        x = x + seam_step

def standing_seams_x_slope(y0, y1, x_ridge, x_sign, half_run, z_eave, z_ridge,
                           eave_over, seam_step=1.12):
    # Roof runs in Y, slopes down toward x_sign * X
    rise = z_ridge - z_eave
    slope_ang = math.degrees(math.atan2(rise, half_run))
    run_full = half_run + eave_over
    z_tip = z_ridge - rise * (run_full / half_run)
    slope_len = math.sqrt(run_full * run_full + (z_ridge - z_tip) * (z_ridge - z_tip))
    nx = x_sign * math.sin(math.radians(slope_ang))
    nz = math.cos(math.radians(slope_ang))
    xm = x_ridge + x_sign * 0.5 * run_full + nx * 0.12
    zm = 0.5 * (z_ridge + z_tip) + nz * 0.12
    ry = x_sign * slope_ang
    y = y0 + 0.55
    while y < y1 - 0.25:
        B(xm, y, zm, slope_len, 0.085, 0.075, 'slate', 0.0, ry, 0.0)
        y = y + seam_step

def build_dormer(cx, y_front, y_back, z_eave_roof, z_wall_top, z_peak, w=2.16):
    hw = 0.5 * w
    d = y_back - y_front
    ym = 0.5 * (y_front + y_back)
    # Dormer brick body (side cheeks and front)
    B(cx, ym, 0.5 * (z_eave_roof + z_wall_top), w, d, z_wall_top - z_eave_roof, 'brick')
    # Triangular brick gable on front and body fill beneath sloped copper roof
    rise = z_peak - z_wall_top
    n_sl = 10
    for i in range(n_sl):
        f0 = i / float(n_sl)
        f1 = (i + 1) / float(n_sl)
        fm = 0.5 * (f0 + f1)
        sw = w * (1.0 - fm) - 0.06
        if sw < 0.06:
            break
        sz = z_wall_top + fm * rise
        B(cx, ym, sz, sw, d, (f1 - f0) * rise + 0.015, 'brick')
    # Pitched green copper dormer roof (ridge running in Y)
    roof_y0 = y_front - 0.18
    roof_y1 = y_back + 0.65
    roof_d = roof_y1 - roof_y0
    roof_ym = 0.5 * (roof_y0 + roof_y1)
    run = hw + 0.16
    ang = math.degrees(math.atan2(rise, hw))
    z_tip = z_peak - rise * (run / hw)
    sl_len = math.sqrt(run * run + (z_peak - z_tip) * (z_peak - z_tip))
    for sgn in (-1.0, 1.0):
        B(cx + sgn * 0.5 * run, roof_ym, 0.5 * (z_peak + z_tip) + 0.04,
          sl_len, roof_d, 0.16, 'copper', 0.0, sgn * ang, 0.0)
    # Copper ridge cap
    B(cx, roof_ym, z_peak + 0.10, 0.24, roof_d, 0.16, 'copper')
    # Front ivory pediment trim
    wall_box(cx, y_front, '-Y', 0.0, 0.10, z_wall_top - 0.02, w + 0.30, 0.22, 0.14, 'ivory')
    ped_len = math.sqrt(run * run + (z_peak - z_tip) * (z_peak - z_tip)) + 0.04
    for sgn in (-1.0, 1.0):
        wall_box(cx, y_front, '-Y', sgn * 0.5 * run, 0.11,
                 0.5 * (z_peak + z_tip) + 0.02, ped_len, 0.22, 0.14, 'ivory', sgn * ang)
    # Dormer 4-pane window
    rect_window(cx, y_front, '-Y', z_eave_roof + 0.30, 1.12, 1.14)

# ---------------------------------------------------------------------------
# Clock face helper (all 4 sides of clock tower)
# ---------------------------------------------------------------------------
def build_clock_face(cx, cy, cz, face, r_dial=1.60):
    # Solid circular iron dial (16 overlapping bars)
    n_bars = 16
    bw = 2.0 * r_dial * math.sin(PI / float(n_bars)) + 0.05
    for i in range(n_bars):
        a = 180.0 * i / float(n_bars)
        wall_box(cx, cy, face, 0.0, 0.045, cz, bw, 0.07, 2.0 * r_dial, 'iron', a)
    # Gold outer bezel ring (32 segments)
    r_bez = r_dial + 0.06
    n_seg = 32
    sw = 2.0 * PI * r_bez / float(n_seg) + 0.03
    for i in range(n_seg):
        a_deg = 360.0 * i / float(n_seg)
        a_rad = math.radians(a_deg)
        u = r_bez * math.cos(a_rad)
        z = cz + r_bez * math.sin(a_rad)
        wall_box(cx, cy, face, u, 0.09, z, sw, 0.12, 0.17, 'gold', 90.0 - a_deg)
    # Inner thin gold ring for crisp clock readability
    r_in = r_dial - 0.12
    sw_in = 2.0 * PI * r_in / float(n_seg) + 0.02
    for i in range(n_seg):
        a_deg = 360.0 * i / float(n_seg)
        a_rad = math.radians(a_deg)
        u = r_in * math.cos(a_rad)
        z = cz + r_in * math.sin(a_rad)
        wall_box(cx, cy, face, u, 0.088, z, sw_in, 0.06, 0.045, 'gold', 90.0 - a_deg)
    # 12 gold hour ticks (12, 3, 6, 9 bolder)
    for i in range(12):
        a_deg = 90.0 - 30.0 * i
        a_rad = math.radians(a_deg)
        major = ((i % 3) == 0)
        tl = 0.28 if major else 0.18
        tw = 0.095 if major else 0.06
        rt = r_dial - 0.24 - 0.5 * tl + 0.08
        u = rt * math.cos(a_rad)
        z = cz + rt * math.sin(a_rad)
        wall_box(cx, cy, face, u, 0.10, z, tw, 0.06, tl, 'gold', 90.0 - a_deg)
    # Hands (approx 10:10 + slim third hand pointing ~4:20)
    def hand(deg_cw, length, width, v_off, tail=0.22):
        rad = math.radians(deg_cw)
        mid = 0.5 * (length - tail)
        u = mid * math.sin(rad)
        z = cz + mid * math.cos(rad)
        wall_box(cx, cy, face, u, v_off, z, width, 0.06, length + tail, 'gold', deg_cw)
    hand(-58.0, 0.94, 0.13, 0.125, 0.20)   # Hour hand (~10 o'clock)
    hand(58.0, 1.32, 0.095, 0.150, 0.24)   # Minute hand (~2 o'clock)
    hand(132.0, 1.18, 0.048, 0.172, 0.18)  # Slim indicator hand (~4:20)
    # Center gold hub
    wall_box(cx, cy, face, 0.0, 0.185, cz, 0.24, 0.09, 0.24, 'gold', 0.0)
    wall_box(cx, cy, face, 0.0, 0.195, cz, 0.22, 0.09, 0.22, 'gold', 45.0)

# ---------------------------------------------------------------------------
# Key dimensions
# ---------------------------------------------------------------------------
Z_PLINTH = 0.85
Z_F1 = 4.70
Z_F2 = 8.30
Z_EAVE = 11.80
Z_RIDGE = 15.20
Z_EAST_RIDGE = 11.50

FR_X0 = -17.0
FR_X1 = 17.0
FR_Y0 = -12.0
FR_Y1 = -4.0

# West wing (longer, 3 storeys) and East wing (shorter, 2 storeys)
WW_X0 = -17.0
WW_X1 = -8.4
WW_Y0 = -4.0
WW_Y1 = 17.6
WW_XC = 0.5 * (WW_X0 + WW_X1)  # -12.7
WW_HW = 0.5 * (WW_X1 - WW_X0)  # 4.3

EW_X0 = 8.4
EW_X1 = 17.0
EW_Y0 = -4.0
EW_Y1 = 10.4
EW_XC = 0.5 * (EW_X0 + EW_X1)  # +12.7
EW_HW = 0.5 * (EW_X1 - EW_X0)  # 4.3

# Clock tower
CT_XC = -11.8
CT_YC = -12.0
CT_HW = 3.2   # 6.4 x 6.4 m brick shaft: x=-15.0..-8.6, y=-15.2..-8.8

# Rotunda
ROT_XC = 13.0
ROT_YC = -12.0
ROT_R = 4.25

# Middle front range bays (6 uniform bays spaced 2.70 m)
BAY_XS = [-5.9, -3.2, -0.5, 2.2, 4.9, 7.6]
ARCH_XS = [-5.9, -0.5, 4.9]
ARCH_R = 1.95
ARCH_SPRING = 2.40

# Glass bridge and spiral stair
BR_X0 = -8.4
BR_X1 = 8.4
BR_Y0 = 2.4
BR_Y1 = 6.0
BR_YC = 4.2
BR_HW = 1.8

ST_XC = 6.40
ST_YC = 8.00
ST_R = 1.85

# ---------------------------------------------------------------------------
# 1. FRONT RANGE (x=-17..17, y=-12..-4) with 3 real through arches
# ---------------------------------------------------------------------------
# Ground floor solid piers/end blocks (full 8 m depth y=-12..-4)
# Left block: x=-17.0 .. -7.85
B_span(FR_X0, -7.85, FR_Y0, FR_Y1, Z_PLINTH, Z_F1, 'brick')
B_span(FR_X0 - 0.10, -7.77, FR_Y0 - 0.10, FR_Y1 + 0.10, 0.0, Z_PLINTH, 'stone')

# Pier 1: x=-3.95 .. -2.45
B_span(-3.95, -2.45, FR_Y0, FR_Y1, Z_PLINTH, Z_F1, 'brick')
B_span(-4.03, -2.37, FR_Y0 - 0.10, FR_Y1 + 0.10, 0.0, Z_PLINTH, 'stone')

# Pier 2: x=+1.45 .. +2.95
B_span(1.45, 2.95, FR_Y0, FR_Y1, Z_PLINTH, Z_F1, 'brick')
B_span(1.37, 3.03, FR_Y0 - 0.10, FR_Y1 + 0.10, 0.0, Z_PLINTH, 'stone')

# Right block: x=+6.85 .. +17.0
B_span(6.85, FR_X1, FR_Y0, FR_Y1, Z_PLINTH, Z_F1, 'brick')
B_span(6.77, FR_X1 + 0.10, FR_Y0 - 0.10, FR_Y1 + 0.10, 0.0, Z_PLINTH, 'stone')

# Brick arch barrel spandrels (full 8 m depth), voussoirs, keystones, imposts & pier quoins
n_sp = 30
for ax in ARCH_XS:
    dx = (2.0 * ARCH_R) / float(n_sp)
    for i in range(n_sp):
        sx = ax - ARCH_R + (i + 0.5) * dx
        off = sx - ax
        zb = ARCH_SPRING + math.sqrt(max(0.0, ARCH_R * ARCH_R - off * off)) + 0.02
        if zb < Z_F1 - 0.02:
            B_span(sx - 0.5 * dx - 0.005, sx + 0.5 * dx + 0.005,
                   FR_Y0, FR_Y1, zb, Z_F1, 'brick')
    # Ivory impost caps & pier quoins on both -Y and +Y faces
    for face, fy in (('-Y', FR_Y0), ('+Y', FR_Y1)):
        sgn = -1.0 if face == '-Y' else 1.0
        for side in (-1.0, 1.0):
            px = ax + side * (ARCH_R + 0.01)
            # Impost block
            B(px + side * 0.16, fy + sgn * 0.06, ARCH_SPRING - 0.02, 0.44, 0.20, 0.22, 'ivory')
            # Slight inner tunnel impost strip
            B(ax + side * (ARCH_R - 0.02), 0.5 * (FR_Y0 + FR_Y1), ARCH_SPRING - 0.02,
              0.08, FR_Y1 - FR_Y0 - 0.04, 0.18, 'ivory')
            # Quoins along pier vertical edges
            edge_quoins(ax, fy, face, (side if face == '-Y' else -side) * ARCH_R,
                        (side if face == '-Y' else -side),
                        Z_PLINTH, ARCH_SPRING - 0.12, step=0.36, h_stone=0.29,
                        long_len=0.42, short_len=0.24, proud=0.06)
        # Voussoir arch ring (19 blocks)
        n_v = 19
        rv = ARCH_R + 0.14
        vw = (PI * rv) / float(n_v) + 0.05
        for j in range(n_v):
            a_deg = 180.0 * (j + 0.5) / float(n_v)
            a_rad = math.radians(a_deg)
            vu = rv * math.cos(a_rad)
            vz = ARCH_SPRING + rv * math.sin(a_rad)
            is_key = (j == n_v // 2)
            vh = 0.44 if is_key else 0.29
            vt = 0.18 if is_key else 0.14
            wall_box(ax, fy, face, vu, 0.5 * vt, vz, vw, vt, vh, 'ivory', 90.0 - a_deg)

# Upper front range walls (Floors 1 and 2, Z=4.70..11.80)
B_span(FR_X0, FR_X1, FR_Y0, FR_Y1, Z_F1, Z_EAVE, 'brick')

# Stringcourses & eaves cornice on front range
B_span(FR_X0 - 0.14, FR_X1 + 0.14, FR_Y0 - 0.14, FR_Y1 + 0.14, Z_F1 - 0.12, Z_F1 + 0.12, 'ivory')
B_span(FR_X0 - 0.14, FR_X1 + 0.14, FR_Y0 - 0.14, FR_Y1 + 0.14, Z_F2 - 0.12, Z_F2 + 0.12, 'ivory')
B_span(FR_X0 - 0.18, FR_X1 + 0.18, FR_Y0 - 0.18, FR_Y1 + 0.18, Z_EAVE - 0.26, Z_EAVE + 0.02, 'ivory')
# Dark slate eave fascia
B_span(FR_X0 - 0.24, FR_X1 + 0.24, FR_Y0 - 0.24, FR_Y1 + 0.24, Z_EAVE - 0.04, Z_EAVE + 0.14, 'slate')

# Front range front-west & front-east corner quoins
corner_quoins(FR_X0, FR_Y0, 1.0, 1.0, Z_PLINTH, Z_EAVE - 0.26)
corner_quoins(FR_X1, FR_Y0, -1.0, 1.0, Z_PLINTH, Z_EAVE - 0.26)

# Front range windows (-Y front middle 6 bays, +Y courtyard middle 6 bays)
for bx in BAY_XS:
    # Front (-Y): Floor 1 arched, Floor 2 rectangular
    arched_window(bx, FR_Y0, '-Y', Z_F1 + 0.62, 1.16, 1.62)
    rect_window(bx, FR_Y0, '-Y', Z_F2 + 0.68, 1.22, 1.84)
    # Rear courtyard (+Y): Floor 1 arched, Floor 2 rectangular
    arched_window(bx, FR_Y1, '+Y', Z_F1 + 0.62, 1.14, 1.62)
    rect_window(bx, FR_Y1, '+Y', Z_F2 + 0.68, 1.18, 1.84)

# Narrow left sliver front windows (-Y, x=-16.05) visible left of clock tower
arched_window(-16.02, FR_Y0, '-Y', Z_PLINTH + 0.62, 0.78, 1.82)
arched_window(-16.02, FR_Y0, '-Y', Z_F1 + 0.62, 0.78, 1.62)
rect_window(-16.02, FR_Y0, '-Y', Z_F2 + 0.68, 0.80, 1.84)

# Front range -X gable end windows (centered under front range gable at y=-8.0)
arched_window(FR_X0, -8.0, '-X', Z_PLINTH + 0.62, 1.18, 1.90)
arched_window(FR_X0, -8.0, '-X', Z_F1 + 0.62, 1.18, 1.62)
arched_window(FR_X0, -8.0, '-X', Z_F2 + 0.68, 1.18, 1.56)

# Front range +X end wall windows (between rotunda at y=-7.75 and East wing at y=-4.0)
arched_window(FR_X1, -5.85, '+X', Z_PLINTH + 0.62, 1.14, 1.90)
rect_window(FR_X1, -5.85, '+X', Z_F1 + 0.62, 1.14, 1.86)
rect_window(FR_X1, -5.85, '+X', Z_F2 + 0.68, 1.14, 1.84)

# Two front facade balconies (at Floor 1 level, Z=4.70)
balcony(-5.0, FR_Y0, '-Y', 5.2, 0.96, Z_F1 + 0.04, n_corbels=5, rail_h=0.94)
balcony(4.0, FR_Y0, '-Y', 5.2, 0.96, Z_F1 + 0.04, n_corbels=5, rail_h=0.94)

# Front range brick gables (-X and +X)
gable_triangle(FR_X0, -8.0, '-X', 4.0, Z_EAVE, Z_RIDGE)
gable_triangle(FR_X1, -8.0, '+X', 4.0, Z_EAVE, Z_RIDGE)

# Front range pitched slate roof (ridge y=-8.0, Z=11.80..15.20)
FR_OVER = 0.38
fr_rise = Z_RIDGE - Z_EAVE
fr_run = 4.0
fr_ang = math.degrees(math.atan2(fr_rise, fr_run))
fr_run_full = fr_run + FR_OVER
fr_ztip = Z_RIDGE - fr_rise * (fr_run_full / fr_run)
fr_slen = math.sqrt(fr_run_full * fr_run_full + (Z_RIDGE - fr_ztip) * (Z_RIDGE - fr_ztip))
fr_rx0 = FR_X0 - 0.36
fr_rx1 = FR_X1 + 0.36

# -Y front slope
B(0.5 * (fr_rx0 + fr_rx1), -8.0 - 0.5 * fr_run_full, 0.5 * (Z_RIDGE + fr_ztip),
  fr_rx1 - fr_rx0, fr_slen, 0.24, 'slate', fr_ang, 0.0, 0.0)
# +Y rear slope (split cleanly around West wing junction so valley stays clean)
B(0.5 * (fr_rx0 + fr_rx1), -8.0 + 0.5 * fr_run_full, 0.5 * (Z_RIDGE + fr_ztip),
  fr_rx1 - fr_rx0, fr_slen, 0.24, 'slate', -fr_ang, 0.0, 0.0)

# Standing seams on front range roof
def skip_fr_front(x):
    if -15.6 < x < -8.0:
        return True
    for ax in ARCH_XS:
        if abs(x - ax) < 1.18:
            return True
    return x > 10.6

def skip_fr_rear(x):
    return (-17.2 < x < -8.3)

standing_seams_y_slope(fr_rx0, fr_rx1, -8.0, -1.0, fr_run, Z_EAVE, Z_RIDGE, FR_OVER, 1.12, skip_fr_front)
standing_seams_y_slope(fr_rx0, fr_rx1, -8.0, 1.0, fr_run, Z_EAVE, Z_RIDGE, FR_OVER, 1.12, skip_fr_rear)

# Front range copper ridge cap
B_span(fr_rx0, -14.8, -8.22, -7.78, Z_RIDGE + 0.08, Z_RIDGE + 0.34, 'copper')
B_span(-8.8, 11.4, -8.22, -7.78, Z_RIDGE + 0.08, Z_RIDGE + 0.34, 'copper')

# 3 Front dormers aligned with Arch 1, Arch 2, Arch 3
for ax in ARCH_XS:
    build_dormer(ax, -11.86, -9.35, 12.10, 13.86, 14.78, w=2.16)

# ---------------------------------------------------------------------------
# 2. WEST WING (x=-17.0..-8.4, y=-4.0..+17.6, 3 storeys, longer)
# ---------------------------------------------------------------------------
B_span(WW_X0, WW_X1, WW_Y0, WW_Y1, Z_PLINTH, Z_EAVE, 'brick')
B_span(WW_X0 - 0.10, WW_X1 + 0.10, WW_Y0, WW_Y1 + 0.10, 0.0, Z_PLINTH, 'stone')
# Stringcourses & cornice
B_span(WW_X0 - 0.14, WW_X1 + 0.14, WW_Y0, WW_Y1 + 0.14, Z_F1 - 0.12, Z_F1 + 0.12, 'ivory')
B_span(WW_X0 - 0.14, WW_X1 + 0.14, WW_Y0, WW_Y1 + 0.14, Z_F2 - 0.12, Z_F2 + 0.12, 'ivory')
B_span(WW_X0 - 0.18, WW_X1 + 0.18, WW_Y0, WW_Y1 + 0.18, Z_EAVE - 0.26, Z_EAVE + 0.02, 'ivory')
B_span(WW_X0 - 0.24, WW_X1 + 0.24, WW_Y0, WW_Y1 + 0.24, Z_EAVE - 0.04, Z_EAVE + 0.14, 'slate')
# Corner quoins on +Y end
corner_quoins(WW_X0, WW_Y1, 1.0, -1.0, Z_PLINTH, Z_EAVE - 0.26)
corner_quoins(WW_X1, WW_Y1, -1.0, -1.0, Z_PLINTH, Z_EAVE - 0.26)

# West wing windows (6 bays along Y, spaced 3.60 m)
WW_BAYS_Y = [-2.2, 1.4, 5.0, 8.6, 12.2, 15.8]
for by in WW_BAYS_Y:
    # Outer -X face: all 3 floors
    arched_window(WW_X0, by, '-X', Z_PLINTH + 0.62, 1.24, 1.90)
    rect_window(WW_X0, by, '-X', Z_F1 + 0.62, 1.26, 1.86)
    rect_window(WW_X0, by, '-X', Z_F2 + 0.68, 1.26, 1.84)
    # Courtyard +X face
    arched_window(WW_X1, by, '+X', Z_PLINTH + 0.62, 1.24, 1.90)
    if abs(by - BR_YC) > 2.2:
        rect_window(WW_X1, by, '+X', Z_F1 + 0.62, 1.26, 1.86)
    rect_window(WW_X1, by, '+X', Z_F2 + 0.68, 1.26, 1.84)

# West wing +Y rear gable end (2 bays wide, 3 storeys)
for gx in (-14.6, -10.8):
    arched_window(gx, WW_Y1, '+Y', Z_PLINTH + 0.62, 1.24, 1.90)
    rect_window(gx, WW_Y1, '+Y', Z_F1 + 0.62, 1.26, 1.86)
    rect_window(gx, WW_Y1, '+Y', Z_F2 + 0.68, 1.26, 1.84)

# West wing courtyard balconies (+X face, visible in top plan)
balcony(WW_X1, -0.9, '+X', 5.0, 0.94, Z_F1 + 0.04, n_corbels=5, rail_h=0.92)
balcony(WW_X1, 11.1, '+X', 5.2, 0.94, Z_F1 + 0.04, n_corbels=5, rail_h=0.92)

# West wing +Y brick gable
gable_triangle(WW_XC, WW_Y1, '+Y', WW_HW, Z_EAVE, Z_RIDGE)

# West wing roof (Z=11.80..15.20, ridge x=-12.7)
WW_OVER = 0.38
ww_rise = Z_RIDGE - Z_EAVE
ww_ang = math.degrees(math.atan2(ww_rise, WW_HW))
ww_run_full = WW_HW + WW_OVER
ww_ztip = Z_RIDGE - ww_rise * (ww_run_full / WW_HW)
ww_slen = math.sqrt(ww_run_full * ww_run_full + (Z_RIDGE - ww_ztip) * (Z_RIDGE - ww_ztip))
ww_ry1 = WW_Y1 + 0.38

# -X slope (merges at front range ridge y=-8.0)
B(WW_XC - 0.5 * ww_run_full, 0.5 * (-8.0 + ww_ry1), 0.5 * (Z_RIDGE + ww_ztip),
  ww_slen, ww_ry1 - (-8.0), 0.24, 'slate', 0.0, -ww_ang, 0.0)
# +X slope north of front range (y=-3.62..ww_ry1)
B(WW_XC + 0.5 * ww_run_full, 0.5 * (-3.62 + ww_ry1), 0.5 * (Z_RIDGE + ww_ztip),
  ww_slen, ww_ry1 - (-3.62), 0.24, 'slate', 0.0, ww_ang, 0.0)
# Exact valley triangle on +X slope (x=-12.7..-8.4, y meets front range +Y slope)
n_val = 14
for i in range(n_val):
    f0 = i / float(n_val)
    f1 = (i + 1) / float(n_val)
    fm = 0.5 * (f0 + f1)
    dx_v = WW_HW / float(n_val)
    xv = WW_XC + fm * WW_HW
    zv = Z_RIDGE - fm * ww_rise
    yv0 = -8.0 + fm * fr_run_full
    yv1 = -3.60
    if yv1 - yv0 > 0.08:
        B(xv, 0.5 * (yv0 + yv1), zv, dx_v / math.cos(math.radians(ww_ang)) + 0.08,
          yv1 - yv0, 0.24, 'slate', 0.0, ww_ang, 0.0)

# West wing standing seams & copper ridge cap
standing_seams_x_slope(-7.6, ww_ry1, WW_XC, -1.0, WW_HW, Z_EAVE, Z_RIDGE, WW_OVER, 1.12)
standing_seams_x_slope(-3.3, ww_ry1, WW_XC, 1.0, WW_HW, Z_EAVE, Z_RIDGE, WW_OVER, 1.12)
B_span(WW_XC - 0.22, WW_XC + 0.22, -8.22, ww_ry1, Z_RIDGE + 0.08, Z_RIDGE + 0.34, 'copper')

# West wing chimneys (2 on +X slope)
chimney(-11.3, -0.8, Z_EAVE, 16.52, 1.12, 1.12)
chimney(-11.3, 13.8, Z_EAVE, 16.52, 1.12, 1.12)

# ---------------------------------------------------------------------------
# 3. EAST WING (x=+8.4..+17.0, y=-4.0..+10.4, 2 storeys, shorter)
# ---------------------------------------------------------------------------
B_span(EW_X0, EW_X1, EW_Y0, EW_Y1, Z_PLINTH, Z_F2, 'brick')
B_span(EW_X0 - 0.10, EW_X1 + 0.10, EW_Y0, EW_Y1 + 0.10, 0.0, Z_PLINTH, 'stone')
# Stringcourse & cornice
B_span(EW_X0 - 0.14, EW_X1 + 0.14, EW_Y0, EW_Y1 + 0.14, Z_F1 - 0.12, Z_F1 + 0.12, 'ivory')
B_span(EW_X0 - 0.18, EW_X1 + 0.18, EW_Y0, EW_Y1 + 0.18, Z_F2 - 0.26, Z_F2 + 0.02, 'ivory')
B_span(EW_X0 - 0.24, EW_X1 + 0.24, EW_Y0, EW_Y1 + 0.24, Z_F2 - 0.04, Z_F2 + 0.14, 'slate')
# Corner quoins on +Y end
corner_quoins(EW_X0, EW_Y1, 1.0, -1.0, Z_PLINTH, Z_F2 - 0.26)
corner_quoins(EW_X1, EW_Y1, -1.0, -1.0, Z_PLINTH, Z_F2 - 0.26)

# East wing windows (4 bays along Y, spaced 3.60 m)
EW_BAYS_Y = [-2.2, 1.4, 5.0, 8.6]
for by in EW_BAYS_Y:
    # Outer +X face: 2 floors
    arched_window(EW_X1, by, '+X', Z_PLINTH + 0.62, 1.24, 1.90)
    rect_window(EW_X1, by, '+X', Z_F1 + 0.62, 1.26, 1.86)
    # Courtyard -X face: 2 floors (skip Floor 1 window at bridge connection)
    arched_window(EW_X0, by, '-X', Z_PLINTH + 0.62, 1.24, 1.90)
    if abs(by - BR_YC) > 2.2:
        rect_window(EW_X0, by, '-X', Z_F1 + 0.62, 1.26, 1.86)

# East wing +Y rear gable end (2 bays wide, 2 storeys)
for gx in (10.8, 14.6):
    arched_window(gx, EW_Y1, '+Y', Z_PLINTH + 0.62, 1.24, 1.90)
    rect_window(gx, EW_Y1, '+Y', Z_F1 + 0.62, 1.26, 1.86)

# East wing +Y brick gable
gable_triangle(EW_XC, EW_Y1, '+Y', EW_HW, Z_F2, Z_EAST_RIDGE)

# East wing pitched slate roof (Z=8.30..11.50, terminates cleanly against front range +Y wall)
EW_OVER = 0.38
ew_rise = Z_EAST_RIDGE - Z_F2
ew_ang = math.degrees(math.atan2(ew_rise, EW_HW))
ew_run_full = EW_HW + EW_OVER
ew_ztip = Z_EAST_RIDGE - ew_rise * (ew_run_full / EW_HW)
ew_slen = math.sqrt(ew_run_full * ew_run_full + (Z_EAST_RIDGE - ew_ztip) * (Z_EAST_RIDGE - ew_ztip))
ew_ry1 = EW_Y1 + 0.38

B(EW_XC - 0.5 * ew_run_full, 0.5 * (EW_Y0 + ew_ry1), 0.5 * (Z_EAST_RIDGE + ew_ztip),
  ew_slen, ew_ry1 - EW_Y0, 0.24, 'slate', 0.0, -ew_ang, 0.0)
B(EW_XC + 0.5 * ew_run_full, 0.5 * (EW_Y0 + ew_ry1), 0.5 * (Z_EAST_RIDGE + ew_ztip),
  ew_slen, ew_ry1 - EW_Y0, 0.24, 'slate', 0.0, ew_ang, 0.0)

standing_seams_x_slope(EW_Y0, ew_ry1, EW_XC, -1.0, EW_HW, Z_F2, Z_EAST_RIDGE, EW_OVER, 1.12)
standing_seams_x_slope(EW_Y0, ew_ry1, EW_XC, 1.0, EW_HW, Z_F2, Z_EAST_RIDGE, EW_OVER, 1.12)
B_span(EW_XC - 0.22, EW_XC + 0.22, EW_Y0, ew_ry1, Z_EAST_RIDGE + 0.08, Z_EAST_RIDGE + 0.32, 'copper')

# East wing chimneys (2 on +X slope)
chimney(14.2, -1.2, Z_F2, 12.84, 1.12, 1.12)
chimney(14.2, 7.4, Z_F2, 12.84, 1.12, 1.12)

# ---------------------------------------------------------------------------
# 4. ROTUNDA (x=13.0, y=-12.0, r=4.25) with smooth copper dome & cupola
# ---------------------------------------------------------------------------
D(ROT_XC, ROT_YC, 0.5 * Z_PLINTH, ROT_R + 0.16, ROT_R + 0.16, Z_PLINTH, 48, 'stone')
D(ROT_XC, ROT_YC, 0.5 * (Z_PLINTH + Z_EAVE), ROT_R, ROT_R, Z_EAVE - Z_PLINTH, 48, 'brick')
# Ivory horizontal belts and slate dome cornice
D(ROT_XC, ROT_YC, Z_F1, ROT_R + 0.16, ROT_R + 0.16, 0.26, 48, 'ivory')
D(ROT_XC, ROT_YC, Z_F2, ROT_R + 0.16, ROT_R + 0.16, 0.26, 48, 'ivory')
D(ROT_XC, ROT_YC, Z_EAVE - 0.14, ROT_R + 0.24, ROT_R + 0.24, 0.28, 48, 'ivory')
D(ROT_XC, ROT_YC, Z_EAVE + 0.10, ROT_R + 0.34, ROT_R + 0.38, 0.20, 48, 'slate')
D(ROT_XC, ROT_YC, Z_EAVE + 0.32, ROT_R + 0.44, ROT_R + 0.48, 0.24, 48, 'slate')

# Rotunda arched windows (3 floors, 6 bays around visible front-to-east arc)
ROT_ANGLES = [-150.0, -120.0, -90.0, -60.0, -30.0, 0.0]
for ang in ROT_ANGLES:
    arched_window(ROT_XC, ROT_YC, ang, Z_PLINTH + 0.62, 1.12, 1.88, base_v=ROT_R)
    arched_window(ROT_XC, ROT_YC, ang, Z_F1 + 0.62, 1.12, 1.62, base_v=ROT_R)
    arched_window(ROT_XC, ROT_YC, ang, Z_F2 + 0.68, 1.12, 1.56, base_v=ROT_R)

# Smooth hemispherical copper dome (14 frustum rings)
DOME_Z0 = Z_EAVE + 0.44   # 12.24
DOME_H = 4.50
DOME_R = 4.58
n_rings = 14
for i in range(n_rings):
    t0 = 0.5 * PI * i / float(n_rings)
    t1 = 0.5 * PI * (i + 1) / float(n_rings)
    z0 = DOME_Z0 + DOME_H * math.sin(t0)
    z1 = DOME_Z0 + DOME_H * math.sin(t1)
    r0 = max(0.86, DOME_R * math.cos(t0))
    r1 = max(0.86, DOME_R * math.cos(t1))
    D(ROT_XC, ROT_YC, 0.5 * (z0 + z1), r0, r1, (z1 - z0) + 0.02, 48, 'copper')

# Rotunda lantern / cupola
CUP_Z0 = DOME_Z0 + DOME_H  # 16.74
D(ROT_XC, ROT_YC, CUP_Z0 + 0.14, 0.98, 0.96, 0.28, 24, 'gold')
D(ROT_XC, ROT_YC, CUP_Z0 + 0.76, 0.72, 0.72, 0.98, 8, 'slate', 22.5)
D(ROT_XC, ROT_YC, CUP_Z0 + 1.30, 0.80, 0.80, 0.12, 8, 'slate', 22.5)
D(ROT_XC, ROT_YC, CUP_Z0 + 1.84, 0.98, 0.09, 1.00, 16, 'slate')
# Gold finial
D(ROT_XC, ROT_YC, CUP_Z0 + 2.44, 0.11, 0.11, 0.22, 16, 'gold')
D(ROT_XC, ROT_YC, CUP_Z0 + 2.66, 0.12, 0.19, 0.14, 16, 'gold')
D(ROT_XC, ROT_YC, CUP_Z0 + 2.80, 0.19, 0.12, 0.14, 16, 'gold')
D(ROT_XC, ROT_YC, CUP_Z0 + 3.00, 0.08, 0.015, 0.28, 12, 'gold')

# ---------------------------------------------------------------------------
# 5. CLOCK TOWER (x=-11.8, y=-12.0, brick 6.4x6.4 m, overall top Z=33.84)
# ---------------------------------------------------------------------------
CT_X0 = CT_XC - CT_HW  # -15.0
CT_X1 = CT_XC + CT_HW  # -8.6
CT_Y0 = CT_YC - CT_HW  # -15.2
CT_Y1 = CT_YC + CT_HW  # -8.8
Z_CLK_BOT = 15.20
Z_CLK_TOP = 19.35

# Plinth and main brick shaft (Floors 0..3 + clock stage)
B_span(CT_X0 - 0.12, CT_X1 + 0.12, CT_Y0 - 0.12, CT_Y1 + 0.12, 0.0, Z_PLINTH, 'stone')
B_span(CT_X0, CT_X1, CT_Y0, CT_Y1, Z_PLINTH, Z_CLK_TOP, 'brick')

# Ivory stringcourses wrapping clock tower
for z_band in (Z_F1, Z_F2, Z_EAVE, Z_CLK_BOT):
    B_span(CT_X0 - 0.18, CT_X1 + 0.18, CT_Y0 - 0.18, CT_Y1 + 0.18,
           z_band - 0.13, z_band + 0.13, 'ivory')

# Corner quoins on all 4 corners of clock tower
corner_quoins(CT_X0, CT_Y0, 1.0, 1.0, Z_PLINTH, Z_CLK_TOP - 0.28)
corner_quoins(CT_X1, CT_Y0, -1.0, 1.0, Z_PLINTH, Z_CLK_TOP - 0.28)
corner_quoins(CT_X0, CT_Y1, 1.0, -1.0, Z_PLINTH, Z_CLK_TOP - 0.28)
corner_quoins(CT_X1, CT_Y1, -1.0, -1.0, Z_PLINTH, Z_CLK_TOP - 0.28)

# Clock tower paired arched windows on -Y face (Floors 0..3)
for wx in (CT_XC - 1.25, CT_XC + 1.25):
    arched_window(wx, CT_Y0, '-Y', Z_PLINTH + 0.62, 1.22, 1.92)
    arched_window(wx, CT_Y0, '-Y', Z_F1 + 0.62, 1.22, 1.62)
    arched_window(wx, CT_Y0, '-Y', Z_F2 + 0.68, 1.22, 1.56)
    arched_window(wx, CT_Y0, '-Y', Z_EAVE + 0.66, 1.22, 1.54)

# Exposed front-most arched window stack on +X and -X clock tower faces (clear of roof)
for z_s, hr in ((Z_PLINTH + 0.62, 1.92), (Z_F1 + 0.62, 1.62),
                (Z_F2 + 0.68, 1.56), (Z_EAVE + 0.66, 1.54)):
    arched_window(CT_X1, -13.65, '+X', z_s, 1.18, hr)
    arched_window(CT_X0, -13.65, '-X', z_s, 1.18, hr)

# Clock faces on all 4 sides of the clock stage
Z_CLK_C = 0.5 * (Z_CLK_BOT + Z_CLK_TOP)  # 17.275
build_clock_face(CT_XC, CT_Y0, Z_CLK_C, '-Y', 1.60)
build_clock_face(CT_XC, CT_Y1, Z_CLK_C, '+Y', 1.60)
build_clock_face(CT_X1, CT_YC, Z_CLK_C, '+X', 1.60)
build_clock_face(CT_X0, CT_YC, Z_CLK_C, '-X', 1.60)

# Belfry cornice & slate deck
B_span(CT_X0 - 0.14, CT_X1 + 0.14, CT_Y0 - 0.14, CT_Y1 + 0.14, 19.04, 19.20, 'ivory')
B_span(CT_X0 - 0.26, CT_X1 + 0.26, CT_Y0 - 0.26, CT_Y1 + 0.26, 19.20, 19.45, 'ivory')
BEL_DECK_HW = 3.58
B_span(CT_XC - BEL_DECK_HW, CT_XC + BEL_DECK_HW,
       CT_YC - BEL_DECK_HW, CT_YC + BEL_DECK_HW, 19.45, 19.72, 'slate')

# Belfry perimeter iron railing (all 4 sides)
RAIL_HW = 3.44
RAIL_Z0 = 19.72
RAIL_H = 0.96
for face, fx, fy in (('-Y', CT_XC, CT_YC - RAIL_HW), ('+Y', CT_XC, CT_YC + RAIL_HW),
                     ('+X', CT_XC + RAIL_HW, CT_YC), ('-X', CT_XC - RAIL_HW, CT_YC)):
    wall_box(fx, fy, face, 0.0, 0.0, RAIL_Z0 + RAIL_H, 2.0 * RAIL_HW + 0.08, 0.075, 0.075, 'iron')
    wall_box(fx, fy, face, 0.0, 0.0, RAIL_Z0 + 0.14, 2.0 * RAIL_HW + 0.08, 0.06, 0.055, 'iron')
    n_b = 26
    for i in range(1, n_b):
        u = -RAIL_HW + (2.0 * RAIL_HW) * i / float(n_b)
        wall_box(fx, fy, face, u, 0.0, RAIL_Z0 + 0.5 * RAIL_H, 0.048, 0.048, RAIL_H, 'iron')
for sx in (-RAIL_HW, RAIL_HW):
    for sy in (-RAIL_HW, RAIL_HW):
        B(CT_XC + sx, CT_YC + sy, RAIL_Z0 + 0.5 * (RAIL_H + 0.08), 0.11, 0.11, RAIL_H + 0.08, 'iron')

# Open belfry: 4 ivory corner piers + 4 open arched sides + hanging gold bell
PIER_OFF = 2.24
PIER_W = 0.86
for sx in (-1.0, 1.0):
    for sy in (-1.0, 1.0):
        px = CT_XC + sx * PIER_OFF
        py = CT_YC + sy * PIER_OFF
        B(px, py, 19.82, PIER_W + 0.14, PIER_W + 0.14, 0.20, 'ivory')
        B(px, py, 20.52, PIER_W, PIER_W, 1.24, 'ivory')
        B(px, py, 21.14, PIER_W + 0.12, PIER_W + 0.12, 0.16, 'ivory')

BEL_OPEN_HW = PIER_OFF - 0.5 * PIER_W   # 1.81 -> 3.62 m clear arch opening
BEL_ARCH_Z = 21.10
BEL_ARCH_RZ = 1.02
BEL_TOP_Z = 22.45
n_bs = 20
for face, fx, fy in (('-Y', CT_XC, CT_YC - PIER_OFF), ('+Y', CT_XC, CT_YC + PIER_OFF),
                     ('+X', CT_XC + PIER_OFF, CT_YC), ('-X', CT_XC - PIER_OFF, CT_YC)):
    dx = (2.0 * BEL_OPEN_HW) / float(n_bs)
    for i in range(n_bs):
        u = -BEL_OPEN_HW + (i + 0.5) * dx
        frac = min(1.0, abs(u) / BEL_OPEN_HW)
        zb = BEL_ARCH_Z + BEL_ARCH_RZ * math.sqrt(max(0.0, 1.0 - frac * frac))
        if zb < BEL_TOP_Z - 0.02:
            wall_box(fx, fy, face, u, 0.0, 0.5 * (zb + BEL_TOP_Z),
                     dx + 0.015, PIER_W, BEL_TOP_Z - zb, 'ivory')
    # Continuous ivory entablature band tying corner piers above arches
    wall_box(fx, fy, face, 0.0, 0.0, BEL_TOP_Z - 0.15,
             2.0 * PIER_OFF + PIER_W + 0.10, PIER_W + 0.08, 0.30, 'ivory')

# Hanging gold bell inside open belfry
B(CT_XC, CT_YC, 22.02, 2.0 * PIER_OFF, 0.24, 0.24, 'wood')
D(CT_XC, CT_YC, 21.94, 0.10, 0.10, 0.34, 12, 'iron')
BELL_PROFILE = [
    (20.48, 20.66, 1.06, 0.90),
    (20.66, 20.90, 0.90, 0.78),
    (20.90, 21.20, 0.78, 0.70),
    (21.20, 21.48, 0.70, 0.65),
    (21.48, 21.70, 0.65, 0.52),
    (21.70, 21.84, 0.52, 0.30),
    (21.84, 21.94, 0.30, 0.14),
]
for z0, z1, r0, r1 in BELL_PROFILE:
    D(CT_XC, CT_YC, 0.5 * (z0 + z1), r0, r1, (z1 - z0) + 0.015, 24, 'gold')
D(CT_XC, CT_YC, 20.42, 0.08, 0.14, 0.18, 12, 'iron')

# Belfry overhanging slate roof rim (visible dark frame in top plan)
B_span(CT_XC - 3.85, CT_XC + 3.85, CT_YC - 3.85, CT_YC + 3.85, 22.45, 22.74, 'slate')

# Flared square copper skirt roof (n=4, phase=45 -> side = r * sqrt(2))
SQ = math.sqrt(2.0)
SKIRT_PROFILE = [
    (22.74, 23.02, 7.36 / SQ, 6.42 / SQ),
    (23.02, 23.56, 6.42 / SQ, 5.18 / SQ),
    (23.56, 24.16, 5.18 / SQ, 4.30 / SQ),
    (24.16, 24.74, 4.30 / SQ, 3.84 / SQ),
]
for z0, z1, r0, r1 in SKIRT_PROFILE:
    D(CT_XC, CT_YC, 0.5 * (z0 + z1), r0, r1, (z1 - z0) + 0.015, 4, 'copper', 45.0)

# Octagonal ivory lantern drum (n=8, phase=22.5 -> flat faces along +/-X, +/-Y)
D(CT_XC, CT_YC, 24.83, 2.15, 2.15, 0.18, 8, 'slate', 22.5)
D(CT_XC, CT_YC, 25.48, 2.02, 2.02, 1.14, 8, 'ivory', 22.5)
D(CT_XC, CT_YC, 26.18, 2.24, 2.26, 0.28, 8, 'slate', 22.5)

# Tall octagonal copper spire (Z=26.32..31.82)
SPIRE_PROFILE = [
    (26.32, 27.16, 2.08, 1.60),
    (27.16, 29.04, 1.60, 0.94),
    (29.04, 31.82, 0.94, 0.08),
]
for z0, z1, r0, r1 in SPIRE_PROFILE:
    D(CT_XC, CT_YC, 0.5 * (z0 + z1), r0, r1, (z1 - z0) + 0.015, 8, 'copper', 22.5)

# Gold finial, iron flagpole (exact max Z = 33.84) & red flag pointing +X
D(CT_XC, CT_YC, 31.92, 0.24, 0.22, 0.20, 16, 'gold')
D(CT_XC, CT_YC, 32.10, 0.14, 0.26, 0.18, 16, 'gold')
D(CT_XC, CT_YC, 32.28, 0.26, 0.14, 0.18, 16, 'gold')
D(CT_XC, CT_YC, 32.40, 0.14, 0.08, 0.08, 16, 'gold')
D(CT_XC, CT_YC, 33.10, 0.055, 0.045, 1.32, 12, 'iron')
D(CT_XC, CT_YC, 33.79, 0.06, 0.02, 0.10, 12, 'gold')  # top = 33.79 + 0.05 = 33.84
B(CT_XC + 0.78, CT_YC, 33.32, 1.44, 0.06, 0.74, 'red')

# ---------------------------------------------------------------------------
# 6. GLASS BRIDGE (x=-8.4..+8.4, y=2.4..6.0, deck at Z=4.70)
# ---------------------------------------------------------------------------
BR_LEN = BR_X1 - BR_X0   # 16.8
BR_XC = 0.5 * (BR_X0 + BR_X1)
Z_TR_BOT = 3.56
Z_TR_TOP = 4.46
Z_BR_DECK = 4.70
Z_BR_WALL = 7.40

# Deck slab and fascia
B_span(BR_X0, BR_X1, BR_Y0, BR_Y1, Z_TR_TOP, Z_BR_DECK, 'slate')
for sy in (BR_Y0 + 0.05, BR_Y1 - 0.05):
    B(BR_XC, sy, 0.5 * (Z_TR_TOP + Z_BR_DECK), BR_LEN, 0.12, Z_BR_DECK - Z_TR_TOP + 0.04, 'iron')
    B(BR_XC, sy, Z_BR_WALL, BR_LEN, 0.16, 0.12, 'copper')

# Open iron X-truss girder underneath (8 bays)
n_tb = 8
tb_dx = BR_LEN / float(n_tb)
for sy in (BR_Y0 + 0.12, BR_Y1 - 0.12):
    B(BR_XC, sy, Z_TR_BOT + 0.06, BR_LEN, 0.14, 0.12, 'iron')
    B(BR_XC, sy, Z_TR_TOP - 0.06, BR_LEN, 0.14, 0.12, 'iron')
for i in range(n_tb + 1):
    tx = BR_X0 + i * tb_dx
    # Cross floor beam tying north and south trusses
    B(tx, BR_YC, Z_TR_BOT + 0.06, 0.12, BR_Y1 - BR_Y0 - 0.16, 0.11, 'iron')
    if 0 < i < n_tb:
        for sy in (BR_Y0 + 0.12, BR_Y1 - 0.12):
            B(tx, sy, 0.5 * (Z_TR_BOT + Z_TR_TOP), 0.10, 0.12, Z_TR_TOP - Z_TR_BOT, 'iron')
for i in range(n_tb):
    tx0 = BR_X0 + i * tb_dx
    tx1 = tx0 + tb_dx
    for sy in (BR_Y0 + 0.12, BR_Y1 - 0.12):
        B_seg((tx0, sy, Z_TR_BOT + 0.08), (tx1, sy, Z_TR_TOP - 0.08), 0.09, 0.08, 'iron')
        B_seg((tx0, sy, Z_TR_TOP - 0.08), (tx1, sy, Z_TR_BOT + 0.08), 0.09, 0.08, 'iron')

# Slim iron column supporting bridge near spiral stair entry
D(5.88, BR_Y1 - 0.12, 0.5 * (Z_TR_BOT + 0.08), 0.14, 0.14, Z_TR_BOT + 0.08, 16, 'iron')
D(5.88, BR_Y1 - 0.12, 0.12, 0.24, 0.20, 0.24, 16, 'stone')

# Glazed vertical side walls
B(BR_XC, BR_Y0 + 0.08, 0.5 * (Z_BR_DECK + Z_BR_WALL), BR_LEN, 0.07, Z_BR_WALL - Z_BR_DECK, 'glass')
B(BR_XC, BR_Y1 - 0.08, 0.5 * (Z_BR_DECK + Z_BR_WALL), BR_LEN, 0.07, Z_BR_WALL - Z_BR_DECK, 'glass')

# Horizontal iron glazing bars on side walls
for bz in (5.60, 6.50):
    B(BR_XC, BR_Y0 + 0.05, bz, BR_LEN, 0.07, 0.06, 'iron')
    B(BR_XC, BR_Y1 - 0.05, bz, BR_LEN, 0.07, 0.06, 'iron')

# Semi-circular glass barrel vault (16 strips)
n_vs = 16
r_v = BR_HW - 0.04
vw_s = (PI * r_v) / float(n_vs) + 0.03
for i in range(n_vs):
    a_deg = 180.0 * (i + 0.5) / float(n_vs)
    a_rad = math.radians(a_deg)
    vy = BR_YC + r_v * math.cos(a_rad)
    vz = Z_BR_WALL + r_v * math.sin(a_rad)
    B(BR_XC, vy, vz, BR_LEN, vw_s, 0.065, 'glass', a_deg - 90.0, 0.0, 0.0)

# Longitudinal iron purlins across curved vault
for a_deg in (30.0, 60.0, 90.0, 120.0, 150.0):
    a_rad = math.radians(a_deg)
    vy = BR_YC + (r_v + 0.03) * math.cos(a_rad)
    vz = Z_BR_WALL + (r_v + 0.03) * math.sin(a_rad)
    B(BR_XC, vy, vz, BR_LEN, 0.065, 0.065, 'iron', a_deg - 90.0, 0.0, 0.0)

# 13 copper arched vault ribs (12 glazed bays, 1.40 m spacing)
n_ribs = 13
for j in range(n_ribs):
    rx_pos = BR_X0 + (BR_LEN * j) / float(n_ribs - 1)
    # Side vertical copper pilasters
    B(rx_pos, BR_Y0 + 0.04, 0.5 * (Z_BR_DECK + Z_BR_WALL), 0.13, 0.13, Z_BR_WALL - Z_BR_DECK + 0.06, 'copper')
    B(rx_pos, BR_Y1 - 0.04, 0.5 * (Z_BR_DECK + Z_BR_WALL), 0.13, 0.13, Z_BR_WALL - Z_BR_DECK + 0.06, 'copper')
    # Vault arch rib segments
    rr = r_v + 0.035
    rsw = (PI * rr) / float(n_vs) + 0.035
    for i in range(n_vs):
        a_deg = 180.0 * (i + 0.5) / float(n_vs)
        a_rad = math.radians(a_deg)
        vy = BR_YC + rr * math.cos(a_rad)
        vz = Z_BR_WALL + rr * math.sin(a_rad)
        B(rx_pos, vy, vz, 0.13, rsw, 0.125, 'copper', a_deg - 90.0, 0.0, 0.0)

# Entry landing and door frame tying spiral stair into north side of bridge
B_span(ST_XC - 0.92, ST_XC + 0.92, BR_Y1 - 0.06, BR_Y1 + 0.68, 4.54, 4.72, 'wood')
for sx in (ST_XC - 0.88, ST_XC + 0.88):
    B(sx, BR_Y1 + 0.30, 5.18, 0.06, 0.72, 0.92, 'iron')
    B(sx, BR_Y1 + 0.02, 5.76, 0.10, 0.12, 2.16, 'iron')
B(ST_XC, BR_Y1 + 0.02, 6.84, 1.86, 0.12, 0.12, 'iron')

# ---------------------------------------------------------------------------
# 7. SPIRAL STAIR (x=+6.40, y=+8.00, r=1.85 m, Z=0.00..4.70 m)
# ---------------------------------------------------------------------------
D(ST_XC, ST_YC, 2.86, 0.16, 0.16, 5.72, 16, 'iron')
D(ST_XC, ST_YC, 0.10, 0.28, 0.24, 0.20, 16, 'stone')

# 30 wooden treads spiraling clockwise 630 deg from -X (180 deg) to bridge landing (-90 deg)
n_st = 30
ang_start = 180.0
ang_sweep = -630.0
rail_pts = []
string_pts = []
for i in range(n_st):
    frac = i / float(n_st - 1)
    a_deg = ang_start + frac * ang_sweep
    a_rad = math.radians(a_deg)
    ca = math.cos(a_rad)
    sa = math.sin(a_rad)
    zt = 0.18 + frac * (Z_BR_DECK - 0.18)
    # Tread plank (radial from pole out to ST_R)
    tc_r = 0.5 * (0.14 + ST_R)
    t_len = ST_R - 0.14
    t_chord = 2.0 * ST_R * math.sin(math.radians(abs(ang_sweep) / (2.0 * float(n_st - 1)))) + 0.09
    B(ST_XC + tc_r * ca, ST_YC + tc_r * sa, zt - 0.05,
      t_len, t_chord, 0.10, 'wood', 0.0, 0.0, a_deg)
    # Ground anchor under bottom tread so stair rests cleanly at Z=0
    if i == 0:
        B(ST_XC + tc_r * ca, ST_YC + tc_r * sa, 0.065,
          t_len, t_chord * 0.9, 0.13, 'wood', 0.0, 0.0, a_deg)
    # Outer iron baluster
    br = ST_R - 0.07
    bx = ST_XC + br * ca
    by = ST_YC + br * sa
    B(bx, by, zt + 0.46, 0.048, 0.048, 0.92, 'iron')
    rail_pts.append((bx, by, zt + 0.92))
    string_pts.append((bx, by, zt - 0.06))

# Continuous helical wood handrail and outer wood stringer ribbon
for i in range(n_st - 1):
    B_seg(rail_pts[i], rail_pts[i + 1], 0.095, 0.105, 'wood')
    B_seg(string_pts[i], string_pts[i + 1], 0.08, 0.22, 'wood')

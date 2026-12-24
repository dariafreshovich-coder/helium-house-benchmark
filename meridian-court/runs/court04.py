# Meridian Court 3D reconstruction (court04)
# Metres, ground Z=0, front faces -Y, top view +Y up.
# Front range outer main walls: x=-17..17, y=-12..-4.
# Overall height including flagpole: 33.84.

PI = math.pi
MAX_H = 33.84

# ---------------------------------------------------------------------------
# Basic geometric helpers
# ---------------------------------------------------------------------------

def wall_frame(ang_deg):
    rad = math.radians(ang_deg)
    nx = math.cos(rad)
    ny = math.sin(rad)
    tx = -ny
    ty = nx
    return nx, ny, tx, ty

def wall_box(cx, cy, z, ang_deg, u, v, w_u, d_v, h, m, ry=0.0):
    nx, ny, tx, ty = wall_frame(ang_deg)
    x = cx + tx * u + nx * v
    y = cy + ty * u + ny * v
    box(x, y, z, max(0.01, w_u), max(0.01, d_v), max(0.01, h), m, 0.0, ry, ang_deg + 90.0)

def strut(x0, y0, z0, x1, y1, z1, th_y, th_z, m):
    dx = x1 - x0
    dy = y1 - y0
    dz = z1 - z0
    ln = math.sqrt(dx * dx + dy * dy + dz * dz)
    if ln < 0.005:
        return
    horiz = math.sqrt(dx * dx + dy * dy)
    ry = -math.degrees(math.atan2(dz, horiz))
    rz = math.degrees(math.atan2(dy, dx))
    box((x0 + x1) * 0.5, (y0 + y1) * 0.5, (z0 + z1) * 0.5, ln, max(0.01, th_y), max(0.01, th_z), m, 0.0, ry, rz)

def wall_strut(cx, cy, z_base, ang_deg, u0, z0, u1, z1, v, th_v, th_perp, m):
    nx, ny, tx, ty = wall_frame(ang_deg)
    x0 = cx + tx * u0 + nx * v
    y0 = cy + ty * u0 + ny * v
    x1 = cx + tx * u1 + nx * v
    y1 = cy + ty * u1 + ny * v
    strut(x0, y0, z_base + z0, x1, y1, z_base + z1, th_v, th_perp, m)

def quoin_column(x, y, z0, z1, sx_dir, sy_dir, m="ivory"):
    # Alternating long/short corner quoin blocks oriented toward sx_dir, sy_dir (+1 or -1)
    step = 0.48
    n = int((z1 - z0) / step)
    bh = (z1 - z0) / max(1, n) - 0.07
    for i in range(n):
        zc = z0 + (i + 0.5) * ((z1 - z0) / max(1, n))
        if i % 2 == 0:
            wx = 0.52
            wy = 0.30
        else:
            wx = 0.30
            wy = 0.52
        px = x + sx_dir * (wx * 0.5 - 0.14)
        py = y + sy_dir * (wy * 0.5 - 0.14)
        box(px, py, zc, wx, wy, max(0.08, bh), m)

def quoin_strip_wall(cx, cy, ang_deg, u_edge, sign_in, z0, z1, m="ivory"):
    # Quoins hugging a single vertical wall edge (e.g. arch pier edge)
    step = 0.48
    n = int((z1 - z0) / step)
    bh = (z1 - z0) / max(1, n) - 0.07
    for i in range(n):
        zc = z0 + (i + 0.5) * ((z1 - z0) / max(1, n))
        wu = 0.38 if i % 2 == 0 else 0.22
        wall_box(cx, cy, zc, ang_deg, u_edge + sign_in * wu * 0.5, 0.07, wu, 0.18, max(0.08, bh), m)

# ---------------------------------------------------------------------------
# Window helpers
# ---------------------------------------------------------------------------

def rect_win(cx, cy, z_bot, ang_deg, u, w, h):
    # Backing dark brick to prevent any light leaks
    wall_box(cx, cy, z_bot + h * 0.5, ang_deg, u, 0.02, w + 0.12, 0.08, h + 0.10, "brick")
    # Glass pane
    wall_box(cx, cy, z_bot + h * 0.5, ang_deg, u, 0.07, w - 0.16, 0.08, h - 0.16, "glass")
    # Outer ivory frame (sides)
    wall_box(cx, cy, z_bot + h * 0.5, ang_deg, u - w * 0.5 + 0.06, 0.10, 0.12, 0.16, h, "ivory")
    wall_box(cx, cy, z_bot + h * 0.5, ang_deg, u + w * 0.5 - 0.06, 0.10, 0.12, 0.16, h, "ivory")
    # Center vertical mullion & horizontal transom
    wall_box(cx, cy, z_bot + h * 0.5, ang_deg, u, 0.11, 0.07, 0.10, h - 0.12, "ivory")
    wall_box(cx, cy, z_bot + h * 0.58, ang_deg, u, 0.11, w - 0.12, 0.10, 0.07, "ivory")
    # Projecting sill and lintel
    wall_box(cx, cy, z_bot - 0.06, ang_deg, u, 0.16, w + 0.28, 0.30, 0.16, "ivory")
    wall_box(cx, cy, z_bot + h + 0.07, ang_deg, u, 0.15, w + 0.26, 0.26, 0.18, "ivory")
    # Keystone
    wall_box(cx, cy, z_bot + h + 0.10, ang_deg, u, 0.19, 0.22, 0.24, 0.26, "ivory")

def arch_win(cx, cy, z_bot, ang_deg, u, w, h, curved_segs=7):
    r = w * 0.5
    spring_h = max(0.3, h - r)
    z_sp = z_bot + spring_h
    # Lower rectangular glass
    wall_box(cx, cy, z_bot + spring_h * 0.5, ang_deg, u, 0.07, w - 0.14, 0.08, spring_h, "glass")
    # Arched glass head (overlapping vertical slices)
    gr = max(0.1, r - 0.07)
    slice_w = (gr * 2.0) / curved_segs
    for i in range(curved_segs):
        du = -gr + (i + 0.5) * slice_w
        gh = math.sqrt(max(0.01, gr * gr - du * du))
        wall_box(cx, cy, z_sp + gh * 0.5, ang_deg, u + du, 0.07, slice_w + 0.03, 0.08, gh, "glass")
    # Side ivory frames
    wall_box(cx, cy, z_bot + spring_h * 0.5, ang_deg, u - r + 0.06, 0.10, 0.12, 0.16, spring_h, "ivory")
    wall_box(cx, cy, z_bot + spring_h * 0.5, ang_deg, u + r - 0.06, 0.10, 0.12, 0.16, spring_h, "ivory")
    # Vertical mullion & horizontal transom at spring
    wall_box(cx, cy, z_bot + (h - 0.08) * 0.5, ang_deg, u, 0.11, 0.07, 0.10, h - 0.08, "ivory")
    wall_box(cx, cy, z_sp - 0.02, ang_deg, u, 0.11, w - 0.10, 0.10, 0.08, "ivory")
    # Sill & impost ears
    wall_box(cx, cy, z_bot - 0.06, ang_deg, u, 0.16, w + 0.28, 0.30, 0.16, "ivory")
    wall_box(cx, cy, z_sp - 0.02, ang_deg, u - r - 0.02, 0.15, 0.20, 0.24, 0.12, "ivory")
    wall_box(cx, cy, z_sp - 0.02, ang_deg, u + r + 0.02, 0.15, 0.20, 0.24, 0.12, "ivory")
    # Ivory semicircular voussoir arch ring
    v_n = 7
    v_r = r + 0.05
    for i in range(v_n):
        a0 = PI * i / v_n
        a1 = PI * (i + 1) / v_n
        am = (a0 + a1) * 0.5
        u0 = u + v_r * math.cos(a0)
        z0 = z_sp + v_r * math.sin(a0)
        u1 = u + v_r * math.cos(a1)
        z1 = z_sp + v_r * math.sin(a1)
        is_key = (i == v_n // 2)
        th = 0.26 if is_key else 0.18
        dv = 0.26 if is_key else 0.20
        wall_strut(cx, cy, 0.0, ang_deg, u0, z0, u1, z1, 0.13, dv, th, "ivory")

# ---------------------------------------------------------------------------
# Balcony, Chimney, Roof & Gable helpers
# ---------------------------------------------------------------------------

def balcony_front(x_center, y_wall, z_deck, width, depth, normal_sign=-1.0):
    # normal_sign = -1 projects toward -Y, +1 toward +Y
    yc = y_wall + normal_sign * depth * 0.5
    # Ivory slab & lower moulding
    box(x_center, yc, z_deck - 0.12, width, depth, 0.24, "ivory")
    box(x_center, yc, z_deck - 0.28, width - 0.14, depth - 0.10, 0.12, "ivory")
    # Corbel brackets underneath
    nb = max(3, int(width / 1.15) + 1)
    for i in range(nb):
        bx = x_center - width * 0.5 + 0.25 + i * ((width - 0.50) / max(1, nb - 1))
        box(bx, y_wall + normal_sign * (depth * 0.42), z_deck - 0.46, 0.18, depth * 0.80, 0.30, "ivory")
        box(bx, y_wall + normal_sign * (depth * 0.24), z_deck - 0.66, 0.16, depth * 0.45, 0.20, "ivory")
    # Iron railing (front + both sides)
    rh = 0.96
    yf = y_wall + normal_sign * (depth - 0.08)
    z_top = z_deck + rh
    z_bot = z_deck + 0.10
    # Front top/bottom rails
    box(x_center, yf, z_top, width - 0.10, 0.07, 0.07, "iron")
    box(x_center, yf, z_bot, width - 0.10, 0.06, 0.05, "iron")
    # Side top/bottom rails
    for sx in (-1.0, 1.0):
        xe = x_center + sx * (width * 0.5 - 0.06)
        box(xe, yc, z_top, 0.07, depth - 0.10, 0.07, "iron")
        box(xe, yc, z_bot, 0.06, depth - 0.10, 0.05, "iron")
        # Corner post with finial cap
        box(xe, yf, z_deck + rh * 0.5 + 0.04, 0.10, 0.10, rh + 0.10, "iron")
        box(xe, yf, z_top + 0.10, 0.13, 0.13, 0.07, "gold")
    # Front balusters
    np = max(4, int(width / 0.24))
    for i in range(1, np):
        px = x_center - (width * 0.5 - 0.06) + i * ((width - 0.12) / np)
        box(px, yf, z_deck + rh * 0.5, 0.045, 0.045, rh, "iron")
    # Side balusters
    ns = max(2, int(depth / 0.26))
    for sx in (-1.0, 1.0):
        xe = x_center + sx * (width * 0.5 - 0.06)
        for j in range(1, ns):
            py = y_wall + normal_sign * (j * (depth - 0.08) / ns)
            box(xe, py, z_deck + rh * 0.5, 0.045, 0.045, rh, "iron")

def balcony_side(x_wall, y_center, z_deck, length, depth, normal_sign=1.0):
    # normal_sign = +1 projects toward +X (courtyard face of long wing)
    xc = x_wall + normal_sign * depth * 0.5
    box(xc, y_center, z_deck - 0.12, depth, length, 0.24, "ivory")
    box(xc, y_center, z_deck - 0.28, depth - 0.10, length - 0.14, 0.12, "ivory")
    nb = max(3, int(length / 1.35) + 1)
    for i in range(nb):
        by = y_center - length * 0.5 + 0.30 + i * ((length - 0.60) / max(1, nb - 1))
        box(x_wall + normal_sign * (depth * 0.42), by, z_deck - 0.46, depth * 0.80, 0.18, 0.30, "ivory")
    rh = 0.96
    xf = x_wall + normal_sign * (depth - 0.08)
    z_top = z_deck + rh
    z_bot = z_deck + 0.10
    box(xf, y_center, z_top, 0.07, length - 0.10, 0.07, "iron")
    box(xf, y_center, z_bot, 0.06, length - 0.10, 0.05, "iron")
    for sy in (-1.0, 1.0):
        ye = y_center + sy * (length * 0.5 - 0.06)
        box(xc, ye, z_top, depth - 0.10, 0.07, 0.07, "iron")
        box(xc, ye, z_bot, depth - 0.10, 0.06, 0.05, "iron")
        box(xf, ye, z_deck + rh * 0.5 + 0.04, 0.10, 0.10, rh + 0.10, "iron")
    np = max(5, int(length / 0.34))
    for i in range(1, np):
        py = y_center - (length * 0.5 - 0.06) + i * ((length - 0.12) / np)
        box(xf, py, z_deck + rh * 0.5, 0.045, 0.045, rh, "iron")

def chimney(x, y, z_bot, z_top, wx=1.15, wy=1.15):
    h = z_top - z_bot
    box(x, y, z_bot + h * 0.5, wx, wy, h, "brick")
    # Corbelled ivory cap
    box(x, y, z_top - 0.30, wx + 0.24, wy + 0.24, 0.22, "ivory")
    box(x, y, z_top - 0.08, wx + 0.34, wy + 0.34, 0.24, "ivory")
    box(x, y, z_top + 0.14, wx - 0.20, wy - 0.20, 0.22, "slate")

def gable_roof_along_x(x0, x1, y_mid, half_d, z_eave, z_ridge, add_mid_band=False):
    w = x1 - x0
    xc = (x0 + x1) * 0.5
    rise = z_ridge - z_eave
    slen = math.sqrt(half_d * half_d + rise * rise)
    pitch = math.degrees(math.atan2(rise, half_d))
    th = 0.24
    # South slope (-Y): rises with +Y -> rx = +pitch
    ys = y_mid - half_d * 0.5
    zm = (z_eave + z_ridge) * 0.5
    box(xc, ys, zm, w, slen, th, "slate", pitch, 0.0, 0.0)
    # North slope (+Y): falls with +Y -> rx = -pitch
    yn = y_mid + half_d * 0.5
    box(xc, yn, zm, w, slen, th, "slate", -pitch, 0.0, 0.0)
    # Copper ridge cap
    box(xc, y_mid, z_ridge + 0.14, w + 0.08, 0.34, 0.28, "copper")
    # Copper fascia trims at eaves
    box(xc, y_mid - half_d, z_eave + 0.02, w + 0.08, 0.20, 0.22, "copper")
    box(xc, y_mid + half_d, z_eave + 0.02, w + 0.08, 0.20, 0.22, "copper")
    # Standing seams across both slopes
    ns = max(4, int(w / 1.05))
    for i in range(ns + 1):
        sx = x0 + i * (w / ns)
        box(sx, ys, zm + 0.13, 0.07, slen, 0.08, "iron", pitch, 0.0, 0.0)
        box(sx, yn, zm + 0.13, 0.07, slen, 0.08, "iron", -pitch, 0.0, 0.0)
    # Mid-slope copper horizontal band on south slope (seen in top plan view)
    if add_mid_band:
        t = 0.42
        by = y_mid - half_d * (1.0 - t)
        bz = z_eave + rise * t + 0.16
        box(xc, by, bz, w + 0.04, 0.32, 0.14, "copper", pitch, 0.0, 0.0)

def gable_roof_along_y(x_mid, y0, y1, half_w, z_eave, z_ridge):
    d = y1 - y0
    yc = (y0 + y1) * 0.5
    rise = z_ridge - z_eave
    slen = math.sqrt(half_w * half_w + rise * rise)
    pitch = math.degrees(math.atan2(rise, half_w))
    th = 0.24
    zm = (z_eave + z_ridge) * 0.5
    # West slope (-X): rises with +X -> ry = -pitch
    xw = x_mid - half_w * 0.5
    box(xw, yc, zm, slen, d, th, "slate", 0.0, -pitch, 0.0)
    # East slope (+X): falls with +X -> ry = +pitch
    xe = x_mid + half_w * 0.5
    box(xe, yc, zm, slen, d, th, "slate", 0.0, pitch, 0.0)
    # Copper ridge cap
    box(x_mid, yc, z_ridge + 0.14, 0.34, d + 0.08, 0.28, "copper")
    # Copper fascia trims at eaves
    box(x_mid - half_w, yc, z_eave + 0.02, 0.20, d + 0.08, 0.22, "copper")
    box(x_mid + half_w, yc, z_eave + 0.02, 0.20, d + 0.08, 0.22, "copper")
    # Standing seams
    ns = max(4, int(d / 1.05))
    for i in range(ns + 1):
        sy = y0 + i * (d / ns)
        box(xw, sy, zm + 0.13, slen, 0.07, 0.08, "iron", 0.0, -pitch, 0.0)
        box(xe, sy, zm + 0.13, slen, 0.07, 0.08, "iron", 0.0, pitch, 0.0)

def gable_end_x(x_wall, y_mid, half_d, z_eave, z_ridge, wall_th=0.45):
    # Brick triangular pediment facing -X or +X
    n = 16
    rise = z_ridge - z_eave
    sh = rise / n
    for i in range(n):
        t = (i + 0.5) / n
        zw = z_eave + t * rise
        dy = max(0.16, 2.0 * half_d * (1.0 - t))
        box(x_wall, y_mid, zw, wall_th, dy, sh + 0.04, "brick")
    # Copper bargeboards along gable slopes
    strut(x_wall, y_mid - half_d - 0.35, z_eave - 0.10, x_wall, y_mid, z_ridge + 0.16, wall_th + 0.22, 0.26, "copper")
    strut(x_wall, y_mid + half_d + 0.35, z_eave - 0.10, x_wall, y_mid, z_ridge + 0.16, wall_th + 0.22, 0.26, "copper")
    # Ivory cornice tie at eave
    box(x_wall, y_mid, z_eave - 0.08, wall_th + 0.24, 2.0 * half_d + 0.36, 0.28, "ivory")

def gable_end_y(x_mid, y_wall, half_w, z_eave, z_ridge, wall_th=0.45):
    # Brick triangular pediment facing -Y or +Y
    n = 16
    rise = z_ridge - z_eave
    sh = rise / n
    for i in range(n):
        t = (i + 0.5) / n
        zw = z_eave + t * rise
        dx = max(0.16, 2.0 * half_w * (1.0 - t))
        box(x_mid, y_wall, zw, dx, wall_th, sh + 0.04, "brick")
    # Copper bargeboards
    strut(x_mid - half_w - 0.35, y_wall, z_eave - 0.10, x_mid, y_wall, z_ridge + 0.16, wall_th + 0.22, 0.26, "copper")
    strut(x_mid + half_w + 0.35, y_wall, z_eave - 0.10, x_mid, y_wall, z_ridge + 0.16, wall_th + 0.22, 0.26, "copper")
    # Ivory cornice tie at eave
    box(x_mid, y_wall, z_eave - 0.08, 2.0 * half_w + 0.36, wall_th + 0.24, 0.28, "ivory")

# ---------------------------------------------------------------------------
# Dormer helper (front slope of main range)
# ---------------------------------------------------------------------------

def dormer(xc, y_front, z_base):
    w = 2.15
    d = 3.05
    h = 1.95
    yc = y_front + d * 0.5
    # Brick dormer body
    box(xc, yc, z_base + h * 0.5, w, d, h, "brick")
    # Pediment triangle on front face (ivory trim + brick core)
    z_top = z_base + h
    z_peak = z_top + 0.85
    for i in range(7):
        t = (i + 0.5) / 7.0
        zw = z_top + t * 0.85
        dw = max(0.15, w * (1.0 - t))
        box(xc, y_front + 0.15, zw, dw, 0.32, 0.18, "brick")
    # Ivory front cornice & gable triangle frame
    box(xc, y_front - 0.06, z_top, w + 0.28, 0.22, 0.16, "ivory")
    strut(xc - w * 0.5 - 0.20, y_front - 0.08, z_top - 0.02, xc, y_front - 0.08, z_peak + 0.06, 0.22, 0.18, "ivory")
    strut(xc + w * 0.5 + 0.20, y_front - 0.08, z_top - 0.02, xc, y_front - 0.08, z_peak + 0.06, 0.22, 0.18, "ivory")
    # Teal copper pitched roof over dormer
    hw = w * 0.5 + 0.26
    rise = 0.90
    slen = math.sqrt(hw * hw + rise * rise)
    pitch = math.degrees(math.atan2(rise, hw))
    box(xc - hw * 0.5, yc - 0.04, z_top + rise * 0.5 + 0.04, slen, d + 0.26, 0.16, "copper", 0.0, -pitch, 0.0)
    box(xc + hw * 0.5, yc - 0.04, z_top + rise * 0.5 + 0.04, slen, d + 0.26, 0.16, "copper", 0.0, pitch, 0.0)
    box(xc, yc - 0.04, z_peak + 0.10, 0.20, d + 0.28, 0.16, "copper")
    # Dormer window
    rect_win(xc, y_front, z_base + 0.30, -90.0, 0.0, 1.38, 1.38)

# ---------------------------------------------------------------------------
# Through arch helper (front range ground floor)
# ---------------------------------------------------------------------------

def through_arch(ac, ar, y_front, y_back, z_spring, z_top):
    depth = y_back - y_front
    yc = (y_front + y_back) * 0.5
    # Brick spandrel slices above semicircular vault across FULL depth
    n = 20
    sw = (2.0 * ar) / n
    for i in range(n):
        u = -ar + (i + 0.5) * sw
        zh = z_spring + math.sqrt(max(0.0, ar * ar - u * u))
        if z_top - zh > 0.02:
            box(ac + u, yc, (zh + z_top) * 0.5, sw + 0.02, depth, z_top - zh, "brick")
    # Ivory archivolts/voussoirs on both front (-Y) and rear (+Y)
    v_n = 16
    vr = ar + 0.12
    for yf, ang in ((y_front, -90.0), (y_back, 90.0)):
        for i in range(v_n):
            a0 = PI * i / v_n
            a1 = PI * (i + 1) / v_n
            u0 = vr * math.cos(a0)
            z0 = z_spring + vr * math.sin(a0)
            u1 = vr * math.cos(a1)
            z1 = z_spring + vr * math.sin(a1)
            is_key = (i == v_n // 2 or i == v_n // 2 - 1)
            th = 0.38 if is_key else 0.28
            dv = 0.28 if is_key else 0.22
            wall_strut(ac, yf, 0.0, ang, u0, z0, u1, z1, 0.10, dv, th, "ivory")
        # Keystone block
        wall_box(ac, yf, z_spring + ar + 0.22, ang, 0.0, 0.16, 0.36, 0.28, 0.52, "ivory")
        # Impost capitals at spring line
        wall_box(ac, yf, z_spring, ang, -ar - 0.14, 0.14, 0.42, 0.30, 0.24, "ivory")
        wall_box(ac, yf, z_spring, ang, ar + 0.14, 0.14, 0.42, 0.30, 0.24, "ivory")
    # Pier inner face quoins (front & back edges inside vault)
    for sx in (-1.0, 1.0):
        px = ac + sx * ar
        box(px, y_front + 0.18, z_spring * 0.5, 0.18, 0.42, z_spring, "ivory")
        box(px, y_back - 0.18, z_spring * 0.5, 0.18, 0.42, z_spring, "ivory")
    # Decorative iron lattice arch truss inside vault (front and rear bays)
    for yt in (y_front + 0.75, y_back - 0.75):
        nt = 8
        z_bot_chord = z_spring + 0.85
        for i in range(nt):
            a0 = PI * (0.14 + 0.72 * i / nt)
            a1 = PI * (0.14 + 0.72 * (i + 1) / nt)
            x0 = ac + (ar - 0.12) * math.cos(a0)
            z0 = z_spring + (ar - 0.12) * math.sin(a0)
            x1 = ac + (ar - 0.12) * math.cos(a1)
            z1 = z_spring + (ar - 0.12) * math.sin(a1)
            strut(x0, yt, z0, x1, yt, z1, 0.07, 0.07, "iron")
            # Cross-bracing rising to arch rib
            zb = z_spring + 0.35 + 0.48 * math.sin((a0 + a1) * 0.5)
            strut(x0, yt, z0, x1, yt, zb, 0.05, 0.05, "iron")
            strut(x0, yt, zb, x1, yt, z1, 0.05, 0.05, "iron")

# ---------------------------------------------------------------------------
# Clock face helper (all 4 faces of Clock Tower)
# ---------------------------------------------------------------------------

def clock_face(cx, cy, cz, ang_deg, r=1.62):
    # Dark slate circular dial built from overlapping vertical slices
    n_sl = 18
    sw = (2.0 * r) / n_sl
    for i in range(n_sl):
        u = -r + (i + 0.5) * sw
        sh = 2.0 * math.sqrt(max(0.01, r * r - u * u))
        wall_box(cx, cy, cz, ang_deg, u, 0.08, sw + 0.02, 0.10, sh, "slate")
    # Outer gold bezel ring
    nb = 24
    br = r + 0.04
    for i in range(nb):
        a0 = 2.0 * PI * i / nb
        a1 = 2.0 * PI * (i + 1) / nb
        u0 = br * math.cos(a0)
        z0 = br * math.sin(a0)
        u1 = br * math.cos(a1)
        z1 = br * math.sin(a1)
        wall_strut(cx, cy, cz, ang_deg, u0, z0, u1, z1, 0.14, 0.16, 0.18, "gold")
    # 12 gold hour ticks
    for h in range(12):
        ah = 2.0 * PI * h / 12.0
        is_q = (h % 3 == 0)
        r_in = r * (0.68 if is_q else 0.78)
        r_out = r * 0.94
        th = 0.11 if is_q else 0.06
        wall_strut(cx, cy, cz, ang_deg, r_in * math.cos(ah), r_in * math.sin(ah), r_out * math.cos(ah), r_out * math.sin(ah), 0.14, 0.08, th, "gold")
    # Center gold boss
    wall_box(cx, cy, cz, ang_deg, 0.0, 0.18, 0.24, 0.14, 0.24, "gold")
    # Hands set to ~10:10 (watchmaker's smile)
    a_hr = math.radians(148.0)
    a_mn = math.radians(32.0)
    wall_strut(cx, cy, cz, ang_deg, 0.0, 0.0, r * 0.54 * math.cos(a_hr), r * 0.54 * math.sin(a_hr), 0.18, 0.08, 0.12, "gold")
    wall_strut(cx, cy, cz, ang_deg, 0.0, 0.0, r * 0.78 * math.cos(a_mn), r * 0.78 * math.sin(a_mn), 0.21, 0.08, 0.08, "gold")

# ---------------------------------------------------------------------------
# Front Range (x=-17..17, y=-12..-4)
# ---------------------------------------------------------------------------

def build_front_range():
    # Stone plinth around ground wall blocks (avoiding arch openings)
    box(-12.65, -8.0, 0.375, 8.70, 8.16, 0.75, "stone")
    box(-3.90, -8.0, 0.375, 1.32, 8.16, 0.75, "stone")
    box(1.10, -8.0, 0.375, 1.32, 8.16, 0.75, "stone")
    box(11.25, -8.0, 0.375, 11.50, 8.16, 0.75, "stone")

    # Ground floor solid brick wall blocks between/outside arches
    box(-12.65, -8.0, 2.60, 8.70, 8.0, 5.20, "brick")
    box(-3.90, -8.0, 2.60, 1.20, 8.0, 5.20, "brick")
    box(1.10, -8.0, 2.60, 1.20, 8.0, 5.20, "brick")
    box(11.25, -8.0, 2.60, 11.50, 8.0, 5.20, "brick")

    # Three real through arches into the courtyard
    for ac in (-6.4, -1.4, 3.6):
        through_arch(ac, 1.90, -12.0, -4.0, 2.95, 5.20)

    # Upper main body (floors 2 and 3, above arches)
    box(0.0, -8.0, 8.45, 34.0, 8.0, 6.50, "brick")

    # Horizontal ivory string courses & eaves cornice (front & rear)
    for zc, h, d_ext in ((5.25, 0.24, 0.34), (8.40, 0.24, 0.32), (11.52, 0.34, 0.56)):
        box(0.0, -8.0, zc, 34.0 + d_ext, 8.0 + d_ext, h, "ivory")
    # Dark slate eave soffit ring
    box(0.0, -8.0, 11.72, 34.6, 8.70, 0.16, "slate")

    # Corner quoins on main front range
    quoin_column(-17.0, -12.0, 0.75, 11.4, -1.0, -1.0)
    quoin_column(17.0, -12.0, 0.75, 11.4, 1.0, -1.0)
    quoin_column(-17.0, -4.0, 0.75, 11.4, -1.0, 1.0)
    quoin_column(17.0, -4.0, 0.75, 11.4, 1.0, 1.0)

    # 6 window bays across front and rear facades
    bays_x = (-7.4, -4.4, -1.4, 1.6, 4.6, 7.6)
    for bx in bays_x:
        # Front (-Y): Floor 2 arched windows, Floor 3 rectangular windows
        arch_win(bx, -12.0, 5.65, -90.0, 0.0, 1.55, 2.35)
        rect_win(bx, -12.0, 8.85, -90.0, 0.0, 1.55, 2.10)
        # Rear courtyard (+Y): Floor 2 arched, Floor 3 rectangular
        arch_win(bx, -4.0, 5.65, 90.0, 0.0, 1.55, 2.35)
        rect_win(bx, -4.0, 8.85, 90.0, 0.0, 1.55, 2.10)

    # Front Range side gable end windows (-X behind tower, +X behind rotunda)
    arch_win(-17.0, -8.0, 1.30, 180.0, 0.0, 1.70, 2.45)
    arch_win(-17.0, -8.0, 5.65, 180.0, 0.0, 1.60, 2.30)
    rect_win(-17.0, -8.0, 8.85, 180.0, 0.0, 1.55, 2.00)

    arch_win(17.0, -8.0, 1.30, 0.0, 0.0, 1.70, 2.45)
    arch_win(17.0, -8.0, 5.65, 0.0, 0.0, 1.60, 2.30)
    rect_win(17.0, -8.0, 8.85, 0.0, 0.0, 1.55, 2.00)

    # Main roof & gable pediments (x=-17..17, ridge y=-8, z=15.5)
    gable_roof_along_x(-17.38, 17.38, -8.0, 4.48, 11.72, 15.52, add_mid_band=True)
    gable_end_x(-17.0, -8.0, 4.0, 11.72, 15.52)
    gable_end_x(17.0, -8.0, 4.0, 11.72, 15.52)

    # 3 copper-roofed dormers centered above bays 1, 3, 5
    for dx in (-7.4, -1.4, 4.6):
        dormer(dx, -12.05, 11.82)

    # 2 front balconies (above Arch 1 and Arch 3)
    balcony_front(-6.4, -12.0, 5.45, 4.70, 1.15, -1.0)
    balcony_front(3.6, -12.0, 5.45, 4.70, 1.15, -1.0)

# ---------------------------------------------------------------------------
# Clock Tower (-X side, front)
# ---------------------------------------------------------------------------

def build_clock_tower():
    cx = -12.2
    cy = -11.4
    w = 5.6
    hw = w * 0.5

    # Stone plinth
    box(cx, cy, 0.40, w + 0.24, w + 0.24, 0.80, "stone")

    # Main brick shaft (4 window storeys + clock storey)
    box(cx, cy, 9.80, w, w, 19.60, "brick")

    # Alternating ivory corner quoins up all 4 corners
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            quoin_column(cx + sx * hw, cy + sy * hw, 0.80, 19.40, sx, sy)

    # Horizontal ivory string courses between storeys
    for zc, h, ext in ((4.20, 0.22, 0.30), (7.80, 0.22, 0.30), (11.40, 0.24, 0.36), (15.00, 0.30, 0.44)):
        box(cx, cy, zc, w + ext, w + ext, h, "ivory")

    # Arched paired windows on Floors 1..4
    floor_zbots = (1.15, 4.75, 8.35, 11.95)
    for fi, zb in enumerate(floor_zbots):
        for u in (-1.12, 1.12):
            # Front (-Y)
            arch_win(cx, cy - hw, zb, -90.0, u, 1.48, 2.50)
            # Left (-X)
            arch_win(cx - hw, cy, zb, 180.0, u, 1.48, 2.50)
            # Right (+X) above front range eave or clear of range
            if fi >= 2 or zb > 11.5:
                arch_win(cx + hw, cy, zb, 0.0, u, 1.48, 2.50)
            elif u < 0.0:
                arch_win(cx + hw, cy, zb, 0.0, u, 1.48, 2.50)
            # Rear (+Y) visible above front range roof
            if fi == 3:
                arch_win(cx, cy + hw, zb, 90.0, u, 1.48, 2.50)

    # Clock face storey (z=15.0..19.6) on all 4 sides
    cz = 17.30
    clock_face(cx, cy - hw, cz, -90.0, 1.62)
    clock_face(cx + hw, cy, cz, 0.0, 1.62)
    clock_face(cx - hw, cy, cz, 180.0, 1.62)
    clock_face(cx, cy + hw, cz, 90.0, 1.62)

    # Belfry floor deck (z=19.4..19.75)
    box(cx, cy, 19.34, w + 0.56, w + 0.56, 0.24, "slate")
    box(cx, cy, 19.60, 6.40, 6.40, 0.32, "ivory")

    # Open belfry perimeter iron railing (all 4 sides)
    rh = 0.96
    z_deck = 19.76
    r_off = 3.04
    for ang in (-90.0, 0.0, 90.0, 180.0):
        nx, ny, tx, ty = wall_frame(ang)
        wx = cx + nx * r_off
        wy = cy + ny * r_off
        wall_box(wx, wy, z_deck + rh, ang, 0.0, 0.0, 6.08, 0.08, 0.08, "iron")
        wall_box(wx, wy, z_deck + 0.10, ang, 0.0, 0.0, 6.08, 0.07, 0.06, "iron")
        nb = 18
        for i in range(nb + 1):
            u = -2.96 + i * (5.92 / nb)
            wall_box(wx, wy, z_deck + rh * 0.5, ang, u, 0.0, 0.05, 0.05, rh, "iron")

    # Open belfry corner piers (ivory)
    po = 2.34
    pw = 0.92
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            box(cx + sx * po, cy + sy * po, 21.30, pw, pw, 3.12, "ivory")
            box(cx + sx * po, cy + sy * po, 19.90, pw + 0.16, pw + 0.16, 0.28, "ivory")
            box(cx + sx * po, cy + sy * po, 22.62, pw + 0.16, pw + 0.16, 0.24, "ivory")

    # Open belfry semicircular arches (all 4 sides)
    ar_b = 1.88
    z_sp_b = 20.82
    z_top_b = 22.86
    for ang in (-90.0, 0.0, 90.0, 180.0):
        nx, ny, tx, ty = wall_frame(ang)
        wx = cx + nx * po
        wy = cy + ny * po
        ns = 14
        sw = (2.0 * ar_b) / ns
        for i in range(ns):
            u = -ar_b + (i + 0.5) * sw
            zh = z_sp_b + math.sqrt(max(0.0, ar_b * ar_b - u * u))
            if z_top_b - zh > 0.03:
                wall_box(wx, wy, (zh + z_top_b) * 0.5, ang, u, 0.0, sw + 0.02, 0.72, z_top_b - zh, "ivory")

    # Hanging gold bell inside the open belfry
    drum(cx, cy, 20.52, 0.98, 0.80, 0.24, 24, "gold")
    drum(cx, cy, 20.86, 0.80, 0.62, 0.44, 24, "gold")
    drum(cx, cy, 21.30, 0.62, 0.54, 0.44, 24, "gold")
    drum(cx, cy, 21.68, 0.54, 0.34, 0.32, 24, "gold")
    drum(cx, cy, 21.94, 0.34, 0.14, 0.22, 16, "gold")
    drum(cx, cy, 22.40, 0.12, 0.12, 0.72, 12, "iron")
    drum(cx, cy, 20.38, 0.14, 0.08, 0.22, 12, "gold")
    # Support yoke beam
    box(cx, cy, 22.25, 4.6, 0.24, 0.26, "iron")

    # Belfry cornice & eave overhang
    box(cx, cy, 22.78, 6.60, 6.60, 0.24, "ivory")
    box(cx, cy, 23.02, 7.04, 7.04, 0.26, "slate")

    # Lower flared square copper roof (n=4, phase=45 aligns flat faces with X/Y)
    drum(cx, cy, 24.12, 4.98, 2.76, 1.98, 4, "copper", 45.0)
    # Dark slate transition collar
    drum(cx, cy, 25.20, 2.04, 2.04, 0.20, 8, "slate", 22.5)
    # Ivory octagonal lantern collar
    drum(cx, cy, 25.95, 1.94, 1.94, 1.32, 8, "ivory", 22.5)
    # Dark slate upper rim collar
    drum(cx, cy, 26.70, 2.16, 2.06, 0.22, 8, "slate", 22.5)
    # Tall octagonal copper spire (z=26.81..31.40)
    drum(cx, cy, 29.105, 2.02, 0.14, 4.59, 8, "copper", 22.5)

    # Gold finial orb & base (z=31.40..32.06)
    drum(cx, cy, 31.50, 0.34, 0.22, 0.22, 16, "gold")
    drum(cx, cy, 31.74, 0.30, 0.30, 0.28, 16, "gold")
    drum(cx, cy, 31.97, 0.24, 0.08, 0.20, 16, "gold")

    # Iron flagpole ending EXACTLY at MAX_H = 33.84
    fp_bot = 31.98
    fp_h = MAX_H - fp_bot
    drum(cx, cy, fp_bot + fp_h * 0.5, 0.055, 0.045, fp_h, 12, "iron")

    # Red flag flying toward +X with slight wave
    box(cx + 0.34, cy + 0.00, 33.28, 0.56, 0.07, 0.68, "red")
    box(cx + 0.86, cy + 0.04, 33.26, 0.54, 0.07, 0.66, "red")
    box(cx + 1.36, cy - 0.02, 33.24, 0.52, 0.07, 0.64, "red")

# ---------------------------------------------------------------------------
# Rotunda (+X side, front)
# ---------------------------------------------------------------------------

def build_rotunda():
    rx = 13.1
    ry = -12.0
    r = 3.80

    # Stone plinth drum
    drum(rx, ry, 0.42, r + 0.14, r + 0.14, 0.84, 32, "stone")

    # Main cylindrical brick wall (z=0.84..11.45)
    drum(rx, ry, 6.145, r, r, 10.61, 32, "brick")

    # Ivory string courses & eaves cornice
    drum(rx, ry, 4.25, r + 0.16, r + 0.16, 0.24, 32, "ivory")
    drum(rx, ry, 7.85, r + 0.16, r + 0.16, 0.24, 32, "ivory")
    drum(rx, ry, 11.48, r + 0.28, r + 0.28, 0.34, 32, "ivory")
    # Dark slate cornice flare ring under dome
    drum(rx, ry, 11.88, r + 0.30, r + 0.48, 0.46, 32, "slate")

    # 3 storeys x 7 curved arched windows around exposed front arc
    win_angles = (-162.0, -138.0, -114.0, -90.0, -66.0, -42.0, -18.0)
    floor_zbots = (1.20, 4.82, 8.42)
    for zb in floor_zbots:
        for wa in win_angles:
            rad = math.radians(wa)
            wx = rx + (r - 0.02) * math.cos(rad)
            wy = ry + (r - 0.02) * math.sin(rad)
            arch_win(wx, wy, zb, wa, 0.0, 1.32, 2.38, curved_segs=5)

    # Smooth hemispherical copper dome (z=12.11..16.35)
    d_r0 = 4.26
    d_z0 = 12.11
    d_h = 4.24
    n_rings = 16
    for i in range(n_rings):
        t0 = i / n_rings
        t1 = (i + 1) / n_rings
        a0 = 0.5 * PI * t0 * 0.90
        a1 = 0.5 * PI * t1 * 0.90
        rr0 = d_r0 * math.cos(a0)
        rr1 = max(0.75, d_r0 * math.cos(a1))
        zz0 = d_z0 + d_h * math.sin(a0) / math.sin(0.5 * PI * 0.90)
        zz1 = d_z0 + d_h * math.sin(a1) / math.sin(0.5 * PI * 0.90)
        drum(rx, ry, (zz0 + zz1) * 0.5, rr0, rr1, max(0.08, zz1 - zz0 + 0.02), 32, "copper")

    # Subtle dome standing-seam ribs (12 meridians)
    for m_i in range(12):
        ma = 2.0 * PI * m_i / 12.0
        for s_i in range(8):
            a0 = 0.5 * PI * (s_i / 8.0) * 0.88
            a1 = 0.5 * PI * ((s_i + 1) / 8.0) * 0.88
            rr0 = (d_r0 + 0.03) * math.cos(a0)
            rr1 = max(0.76, (d_r0 + 0.03) * math.cos(a1))
            zz0 = d_z0 + d_h * math.sin(a0) / math.sin(0.5 * PI * 0.90)
            zz1 = d_z0 + d_h * math.sin(a1) / math.sin(0.5 * PI * 0.90)
            strut(
                rx + rr0 * math.cos(ma), ry + rr0 * math.sin(ma), zz0,
                rx + rr1 * math.cos(ma), ry + rr1 * math.sin(ma), zz1,
                0.06, 0.07, "iron"
            )

    # Lantern / Cupola atop dome
    drum(rx, ry, 16.42, 1.04, 1.04, 0.24, 16, "gold")
    drum(rx, ry, 17.08, 0.86, 0.86, 1.12, 16, "slate")
    drum(rx, ry, 17.74, 1.00, 0.96, 0.20, 16, "gold")
    drum(rx, ry, 18.28, 0.92, 0.14, 0.92, 16, "slate")
    # Gold finial
    drum(rx, ry, 18.88, 0.22, 0.12, 0.30, 12, "gold")
    drum(rx, ry, 19.16, 0.10, 0.04, 0.32, 12, "gold")

# ---------------------------------------------------------------------------
# Unequal Courtyard Wings
# ---------------------------------------------------------------------------

def build_long_wing():
    # Long 3-storey wing on -X side: x=-17.0..-8.6, y=-4.0..+19.0
    x0, x1 = -17.0, -8.6
    y0, y1 = -4.0, 19.0
    xc = (x0 + x1) * 0.5
    yc = (y0 + y1) * 0.5
    w = x1 - x0
    d = y1 - y0

    # Stone plinth
    box(xc, yc, 0.38, w + 0.18, d + 0.18, 0.76, "stone")
    # Main brick shell
    box(xc, yc, 5.85, w, d, 11.70, "brick")

    # Ivory string courses & eaves cornice
    for zc, h, ext in ((4.25, 0.24, 0.28), (7.85, 0.24, 0.28), (11.50, 0.32, 0.52)):
        box(xc, yc, zc, w + ext, d + ext, h, "ivory")
    box(xc, yc, 11.72, w + 0.60, d + 0.60, 0.16, "slate")

    # Corner quoins at rear (+Y) corners
    quoin_column(x0, y1, 0.76, 11.40, -1.0, 1.0)
    quoin_column(x1, y1, 0.76, 11.40, 1.0, 1.0)

    # Side wall windows (-X outer wall: 6 bays; +X courtyard wall: skip bridge bay at y=3..7 F2)
    bays_y = (-1.5, 2.0, 5.5, 9.0, 12.5, 16.0)
    for by in bays_y:
        # Outer (-X) wall
        arch_win(x0, by, 1.25, 180.0, 0.0, 1.72, 2.48)
        rect_win(x0, by, 4.85, 180.0, 0.0, 1.72, 2.18)
        rect_win(x0, by, 8.45, 180.0, 0.0, 1.72, 2.18)
        # Inner (+X) courtyard wall
        arch_win(x1, by, 1.25, 0.0, 0.0, 1.72, 2.48)
        if by < 3.0 or by > 7.0:
            rect_win(x1, by, 4.85, 0.0, 0.0, 1.72, 2.18)
        rect_win(x1, by, 8.45, 0.0, 0.0, 1.72, 2.18)

    # Rear (+Y) gable wall: 3 bays
    for bx in (-15.3, -12.8, -10.3):
        arch_win(bx, y1, 1.25, 90.0, 0.0, 1.55, 2.48)
        rect_win(bx, y1, 4.85, 90.0, 0.0, 1.55, 2.18)
        rect_win(bx, y1, 8.45, 90.0, 0.0, 1.55, 2.18)

    # Gable slate roof running straight into front range ridge (y=-8.0)
    gable_roof_along_y(xc, -8.0, y1 + 0.36, w * 0.5 + 0.44, 11.72, 15.52)
    gable_end_y(xc, y1, w * 0.5, 11.72, 15.52)

    # 2 brick chimneys on east slope (matching top plan view)
    chimney(-11.55, -0.8, 12.6, 17.55, 1.18, 1.18)
    chimney(-11.55, 14.8, 12.6, 17.55, 1.18, 1.18)

    # 2 courtyard balconies along +X inner face (matching top plan view)
    balcony_side(x1, -0.4, 4.95, 6.0, 1.12, 1.0)
    balcony_side(x1, 12.5, 4.95, 10.2, 1.12, 1.0)

def build_short_wing():
    # Short 2-storey wing on +X side: x=+9.0..+17.0, y=-4.0..+12.0
    x0, x1 = 9.0, 17.0
    y0, y1 = -4.0, 12.0
    xc = (x0 + x1) * 0.5
    yc = (y0 + y1) * 0.5
    w = x1 - x0
    d = y1 - y0

    # Stone plinth
    box(xc, yc, 0.38, w + 0.18, d + 0.18, 0.76, "stone")
    # Main brick shell (2 storeys!)
    box(xc, yc, 4.15, w, d, 8.30, "brick")

    # Ivory string course & eaves cornice
    box(xc, yc, 4.25, w + 0.28, d + 0.28, 0.24, "ivory")
    box(xc, yc, 8.14, w + 0.52, d + 0.52, 0.32, "ivory")
    box(xc, yc, 8.34, w + 0.60, d + 0.60, 0.16, "slate")

    # Corner quoins at rear (+Y) corners
    quoin_column(x0, y1, 0.76, 8.02, -1.0, 1.0)
    quoin_column(x1, y1, 0.76, 8.02, 1.0, 1.0)

    # Side wall windows (+X outer: 4 bays; -X courtyard: skip bridge bay y=3..7 F2)
    bays_y = (-1.6, 2.0, 5.6, 9.2)
    for by in bays_y:
        arch_win(x1, by, 1.25, 0.0, 0.0, 1.72, 2.48)
        rect_win(x1, by, 4.88, 0.0, 0.0, 1.72, 2.18)
        arch_win(x0, by, 1.25, 180.0, 0.0, 1.72, 2.48)
        if by < 3.0 or by > 7.0:
            rect_win(x0, by, 4.88, 180.0, 0.0, 1.72, 2.18)

    # Rear (+Y) gable wall: 3 bays
    for bx in (10.6, 13.0, 15.4):
        arch_win(bx, y1, 1.25, 90.0, 0.0, 1.52, 2.48)
        rect_win(bx, y1, 4.88, 90.0, 0.0, 1.52, 2.18)

    # Gable slate roof running into front range north slope
    gable_roof_along_y(xc, -7.8, y1 + 0.36, w * 0.5 + 0.44, 8.34, 11.90)
    gable_end_y(xc, y1, w * 0.5, 8.34, 11.90)

    # 2 brick chimneys on east slope (matching top plan view)
    chimney(14.20, -1.6, 9.4, 13.95, 1.15, 1.15)
    chimney(14.20, 9.2, 9.4, 13.95, 1.15, 1.15)

# ---------------------------------------------------------------------------
# Glass Bridge spanning courtyard between the wings
# ---------------------------------------------------------------------------

def build_glass_bridge():
    x0, x1 = -8.65, 9.05
    xc = (x0 + x1) * 0.5
    length = x1 - x0
    yc = 5.0
    hw = 1.80
    y_s = yc - hw
    y_n = yc + hw
    z_truss_bot = 4.05
    z_floor = 4.95
    z_eave = 7.35
    r_vault = hw + 0.04

    # Floor deck & underside trim
    box(xc, yc, z_floor - 0.12, length, hw * 2.0 + 0.08, 0.24, "slate")
    box(xc, yc, z_floor + 0.03, length, hw * 2.0 - 0.10, 0.08, "wood")

    # Side glass walls
    wall_h = z_eave - z_floor
    box(xc, y_s + 0.06, z_floor + wall_h * 0.5, length, 0.10, wall_h, "glass")
    box(xc, y_n - 0.06, z_floor + wall_h * 0.5, length, 0.10, wall_h, "glass")

    # Horizontal copper side rails & top fascia
    for ys in (y_s, y_n):
        box(xc, ys, z_floor + 0.05, length, 0.18, 0.16, "copper")
        box(xc, ys, z_floor + 1.15, length, 0.16, 0.10, "copper")
        box(xc, ys, z_eave, length, 0.20, 0.18, "copper")

    # Underside steel/iron truss chords & diagonal X-bracing
    n_t = 9
    dt = length / n_t
    for ys in (y_s + 0.08, y_n - 0.08):
        box(xc, ys, z_truss_bot, length, 0.16, 0.16, "iron")
        for i in range(n_t):
            xa = x0 + i * dt
            xb = x0 + (i + 1) * dt
            box(xa, ys, (z_truss_bot + z_floor) * 0.5, 0.12, 0.12, z_floor - z_truss_bot, "iron")
            strut(xa, ys, z_truss_bot, xb, ys, z_floor - 0.08, 0.09, 0.09, "iron")
            strut(xa, ys, z_floor - 0.08, xb, ys, z_truss_bot, 0.09, 0.09, "iron")
        box(x1, ys, (z_truss_bot + z_floor) * 0.5, 0.12, 0.12, z_floor - z_truss_bot, "iron")
    # Underside cross-beams
    for i in range(n_t + 1):
        xp = x0 + i * dt
        box(xp, yc, z_truss_bot + 0.04, 0.14, hw * 2.0, 0.14, "iron")

    # Barrel-vaulted glass roof (12 angular segments)
    n_seg = 12
    for i in range(n_seg):
        a0 = PI * i / n_seg
        a1 = PI * (i + 1) / n_seg
        am = (a0 + a1) * 0.5
        seg_w = 2.0 * r_vault * math.sin(0.5 * PI / n_seg) + 0.04
        py = yc + r_vault * math.cos(am)
        pz = z_eave + r_vault * math.sin(am)
        # Tilt tangent along Y-Z plane: tangent vector is (-sin am, cos am), slope angle = am - 90
        tilt = math.degrees(am) - 90.0
        box(xc, py, pz, length, seg_w, 0.08, "glass", tilt, 0.0, 0.0)

    # 17 curved copper arch ribs & vertical copper mullions
    n_ribs = 16
    dr = length / n_ribs
    for i in range(n_ribs + 1):
        rx = x0 + i * dr
        box(rx, y_s, z_floor + wall_h * 0.5, 0.11, 0.16, wall_h, "copper")
        box(rx, y_n, z_floor + wall_h * 0.5, 0.11, 0.16, wall_h, "copper")
        for s in range(n_seg):
            a0 = PI * s / n_seg
            a1 = PI * (s + 1) / n_seg
            y0 = yc + (r_vault + 0.04) * math.cos(a0)
            z0 = z_eave + (r_vault + 0.04) * math.sin(a0)
            y1 = yc + (r_vault + 0.04) * math.cos(a1)
            z1 = z_eave + (r_vault + 0.04) * math.sin(a1)
            strut(rx, y0, z0, rx, y1, z1, 0.11, 0.11, "copper")

# ---------------------------------------------------------------------------
# Exterior Spiral Stair (courtyard, north of glass bridge beside short wing)
# ---------------------------------------------------------------------------

def build_spiral_stair():
    sx = 6.75
    sy = 9.15
    r_in = 0.20
    r_out = 2.15
    z_top = 4.95
    n_steps = 30
    dz = z_top / n_steps
    # Sweeps ~405 degrees from bottom facing +Y around to landing at bridge (-Y)
    ang_start = 150.0
    ang_total = 420.0

    # Central iron newel column
    drum(sx, sy, z_top * 0.5 + 0.55, 0.18, 0.18, z_top + 1.10, 16, "iron")
    drum(sx, sy, z_top + 1.18, 0.24, 0.24, 0.14, 16, "gold")

    # Helical wood treads + outer iron balusters + wood handrail
    prev_hx = None
    prev_hy = None
    prev_hz = None
    for i in range(n_steps):
        ang = ang_start + ang_total * (i / max(1, n_steps - 1))
        rad = math.radians(ang)
        z_t = (i + 1) * dz
        t_len = r_out - r_in
        r_mid = (r_in + r_out) * 0.5
        tx = sx + r_mid * math.cos(rad)
        ty = sy + r_mid * math.sin(rad)
        # Wedge-like tread (wider approximation using two overlapping boxes for crisp solid circle in top view)
        box(tx, ty, z_t - 0.06, t_len, 0.56, 0.12, "wood", 0.0, 0.0, ang)
        # Outer iron riser / rim block
        ox = sx + (r_out - 0.08) * math.cos(rad)
        oy = sy + (r_out - 0.08) * math.sin(rad)
        if i > 0:
            box(ox, oy, z_t - dz * 0.5 - 0.04, 0.06, 0.06, dz, "iron")
        # Outer baluster post
        bx = sx + (r_out - 0.10) * math.cos(rad)
        by = sy + (r_out - 0.10) * math.sin(rad)
        h_rail = 0.96
        box(bx, by, z_t + h_rail * 0.5, 0.055, 0.055, h_rail, "iron")
        # Continuous helical wood handrail
        hz = z_t + h_rail
        if prev_hx is not None:
            strut(prev_hx, prev_hy, prev_hz, bx, by, hz, 0.09, 0.09, "wood")
        prev_hx = bx
        prev_hy = by
        prev_hz = hz

    # Circular top wood landing platform (matches brown circle in top plan view!)
    drum(sx, sy, z_top - 0.08, r_out + 0.02, r_out + 0.02, 0.16, 28, "wood")
    # Short landing bridge into Glass Bridge north side (y=6.80)
    box(sx, 7.20, z_top - 0.08, 1.55, 1.25, 0.16, "wood")
    # 2 dark iron support legs underneath outer landing edge toward bridge
    for lx in (sx - 0.65, sx + 0.65):
        box(lx, 6.85, (z_top - 0.16) * 0.5, 0.16, 0.16, z_top - 0.16, "iron")

# ---------------------------------------------------------------------------
# Assemble Meridian Court
# ---------------------------------------------------------------------------

build_front_range()
build_clock_tower()
build_rotunda()
build_long_wing()
build_short_wing()
build_glass_bridge()
build_spiral_stair()

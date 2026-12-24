# Meridian Court - court07
# Exact procedural reconstruction in metres (Z=0 ground, front -Y, top +Y up)
# Front range main walls: x=-17..17, y=-12..-4
# Overall height including flagpole: 33.84

_MAX_PRIMS = 12000
_prim_count = 0

def B(x, y, z, w, d, h, m, rx=0.0, ry=0.0, rz=0.0):
    global _prim_count
    if _prim_count >= _MAX_PRIMS:
        return
    if w <= 0.001 or d <= 0.001 or h <= 0.001:
        return
    box(x, y, z, w, d, h, m, rx, ry, rz)
    _prim_count += 1

def D(x, y, z, r0, r1, h, n, m, phase=0.0):
    global _prim_count
    if _prim_count >= _MAX_PRIMS:
        return
    if r0 <= 0.001 or r1 <= 0.001 or h <= 0.001:
        return
    drum(x, y, z, r0, r1, h, int(n), m, phase)
    _prim_count += 1

def seg_xz(x0, z0, x1, z1, y, d, h, m):
    dx = x1 - x0
    dz = z1 - z0
    ln = math.sqrt(dx * dx + dz * dz)
    if ln <= 0.005:
        return
    ry = -math.degrees(math.atan2(dz, dx))
    B((x0 + x1) * 0.5, y, (z0 + z1) * 0.5, ln, d, h, m, 0.0, ry, 0.0)

def seg_yz(y0, z0, y1, z1, x, w, h, m):
    dy = y1 - y0
    dz = z1 - z0
    ln = math.sqrt(dy * dy + dz * dz)
    if ln <= 0.005:
        return
    rx = math.degrees(math.atan2(dz, dy))
    B(x, (y0 + y1) * 0.5, (z0 + z1) * 0.5, w, ln, h, m, rx, 0.0, 0.0)

def seg_xy(x0, y0, x1, y1, z, d, h, m):
    dx = x1 - x0
    dy = y1 - y0
    ln = math.sqrt(dx * dx + dy * dy)
    if ln <= 0.005:
        return
    rz = math.degrees(math.atan2(dy, dx))
    B((x0 + x1) * 0.5, (y0 + y1) * 0.5, z, ln, d, h, m, 0.0, 0.0, rz)

# ============================================================
# Orientation helper for facade windows/elements
# face: 'S' (-Y normal), 'N' (+Y normal), 'W' (-X normal), 'E' (+X normal)
# u is horizontal tangent rightwards when facing the wall from outside
# ============================================================
def wall_box(face, coord, u, z, uw, thick, h, m, du=0.0, dnorm=0.0):
    if face == 'S':
        B(u + du, coord - dnorm, z, uw, thick, h, m)
    elif face == 'N':
        B(u + du, coord + dnorm, z, uw, thick, h, m)
    elif face == 'W':
        B(coord - dnorm, u + du, z, thick, uw, h, m)
    else:
        B(coord + dnorm, u + du, z, thick, uw, h, m)

def wall_seg(face, coord, u0, z0, u1, z1, thick, h, m, dnorm=0.0):
    if face == 'S':
        seg_xz(u0, z0, u1, z1, coord - dnorm, thick, h, m)
    elif face == 'N':
        seg_xz(u0, z0, u1, z1, coord + dnorm, thick, h, m)
    elif face == 'W':
        seg_yz(u0, z0, u1, z1, coord - dnorm, thick, h, m)
    else:
        seg_yz(u0, z0, u1, z1, coord + dnorm, thick, h, m)

def rect_window(face, coord, u, z_bot, w, h, trim_m='ivory', mullions=True):
    zc = z_bot + h * 0.5
    wall_box(face, coord, u, zc, w, 0.14, h, 'glass', 0.0, 0.02)
    # Frame
    ft = 0.16
    wall_box(face, coord, u, z_bot + h + 0.10, w + 0.36, 0.24, 0.22, trim_m, 0.0, 0.09)  # lintel
    wall_box(face, coord, u, z_bot - 0.09, w + 0.38, 0.28, 0.18, trim_m, 0.0, 0.11)      # sill
    wall_box(face, coord, u, zc, ft, 0.18, h + 0.10, trim_m, -(w * 0.5 + ft * 0.35), 0.07)
    wall_box(face, coord, u, zc, ft, 0.18, h + 0.10, trim_m, +(w * 0.5 + ft * 0.35), 0.07)
    # Keystone
    wall_box(face, coord, u, z_bot + h + 0.14, 0.24, 0.28, 0.30, trim_m, 0.0, 0.12)
    if mullions:
        wall_box(face, coord, u, zc, 0.07, 0.16, h, trim_m, 0.0, 0.05)
        wall_box(face, coord, u, z_bot + h * 0.55, w, 0.16, 0.07, trim_m, 0.0, 0.05)

def arched_window(face, coord, u, z_bot, w, h, trim_m='ivory', segs=7):
    r = w * 0.5
    z_spring = z_bot + max(0.4, h - r)
    rect_h = z_spring - z_bot
    # Lower glass
    wall_box(face, coord, u, z_bot + rect_h * 0.5, w, 0.14, rect_h, 'glass', 0.0, 0.02)
    # Upper arched glass approximation
    for i in range(segs):
        a0 = math.pi * i / segs
        a1 = math.pi * (i + 1) / segs
        am = 0.5 * (a0 + a1)
        sy = math.sin(am) * r
        cx = math.cos(am) * r
        if sy > 0.06:
            # horizontal slice or vertical slice
            bw = w / segs * 1.15
            u_slice = u + (i + 0.5 - segs * 0.5) * (w / segs)
            frac = abs(u_slice - u) / max(0.01, r)
            sh = r * math.sqrt(max(0.04, 1.0 - frac * frac))
            wall_box(face, coord, u_slice, z_spring + sh * 0.5, bw, 0.14, sh, 'glass', 0.0, 0.02)
    # Sill & jambs
    ft = 0.16
    wall_box(face, coord, u, z_bot - 0.09, w + 0.36, 0.28, 0.18, trim_m, 0.0, 0.11)
    wall_box(face, coord, u, z_bot + rect_h * 0.5, ft, 0.18, rect_h + 0.04, trim_m, -(r + ft * 0.35), 0.07)
    wall_box(face, coord, u, z_bot + rect_h * 0.5, ft, 0.18, rect_h + 0.04, trim_m, +(r + ft * 0.35), 0.07)
    # Archivolt segments
    ro = r + 0.10
    for i in range(segs):
        a0 = math.pi * i / segs
        a1 = math.pi * (i + 1) / segs
        u0 = u + math.cos(a0) * ro
        z0 = z_spring + math.sin(a0) * ro
        u1 = u + math.cos(a1) * ro
        z1 = z_spring + math.sin(a1) * ro
        wall_seg(face, coord, u0, z0, u1, z1, 0.22, 0.20, trim_m, 0.08)
    # Keystone
    wall_box(face, coord, u, z_spring + ro + 0.02, 0.26, 0.28, 0.34, trim_m, 0.0, 0.12)
    # Mullions
    wall_box(face, coord, u, z_bot + (h - 0.08) * 0.5, 0.07, 0.16, h - 0.12, trim_m, 0.0, 0.05)
    wall_box(face, coord, u, z_spring, w, 0.16, 0.08, trim_m, 0.0, 0.05)
    wall_box(face, coord, u, z_bot + rect_h * 0.5, w, 0.16, 0.06, trim_m, 0.0, 0.05)

def corner_quoins(cx, cy, z0, z1, qsize=0.48, qh=0.42, step=0.62, m='ivory'):
    z = z0 + qh * 0.5
    idx = 0
    while z + qh * 0.25 <= z1:
        if idx % 2 == 0:
            B(cx, cy, z, qsize * 1.45, qsize * 0.90, qh, m)
        else:
            B(cx, cy, z, qsize * 0.90, qsize * 1.45, qh, m)
        z += step
        idx += 1

def gable_roof_x(x0, x1, y_mid, half_d, z_eave, z_ridge, mat='slate', ridge_mat='copper', ribs=True, rib_step=1.15):
    cx = (x0 + x1) * 0.5
    length = x1 - x0
    dz = z_ridge - z_eave
    slope_len = math.sqrt(half_d * half_d + dz * dz) + 0.45
    ang = math.degrees(math.atan2(dz, half_d))
    zc = (z_eave + z_ridge) * 0.5
    # South slope (faces -Y, +Z -> rx = +ang)
    B(cx, y_mid - half_d * 0.5, zc, length, slope_len, 0.26, mat, ang, 0.0, 0.0)
    # North slope (faces +Y, +Z -> rx = -ang)
    B(cx, y_mid + half_d * 0.5, zc, length, slope_len, 0.26, mat, -ang, 0.0, 0.0)
    # Ridge cap
    B(cx, y_mid, z_ridge + 0.14, length + 0.16, 0.42, 0.26, ridge_mat)
    # Eave fascia trims
    B(cx, y_mid - half_d - 0.12, z_eave - 0.04, length + 0.12, 0.26, 0.26, 'copper')
    B(cx, y_mid + half_d + 0.12, z_eave - 0.04, length + 0.12, 0.26, 0.26, 'copper')
    if ribs:
        x = x0 + 0.6
        while x < x1 - 0.3:
            B(x, y_mid - half_d * 0.5, zc + 0.14, 0.08, slope_len - 0.15, 0.10, 'iron', ang, 0.0, 0.0)
            B(x, y_mid + half_d * 0.5, zc + 0.14, 0.08, slope_len - 0.15, 0.10, 'iron', -ang, 0.0, 0.0)
            x += rib_step

def gable_roof_y(y0, y1, x_mid, half_w, z_eave, z_ridge, mat='slate', ridge_mat='copper', ribs=True, rib_step=1.15):
    cy = (y0 + y1) * 0.5
    length = y1 - y0
    dz = z_ridge - z_eave
    slope_len = math.sqrt(half_w * half_w + dz * dz) + 0.45
    ang = math.degrees(math.atan2(dz, half_w))
    zc = (z_eave + z_ridge) * 0.5
    # West slope (faces -X, +Z -> ry = -ang)
    B(x_mid - half_w * 0.5, cy, zc, slope_len, length, 0.26, mat, 0.0, -ang, 0.0)
    # East slope (faces +X, +Z -> ry = +ang)
    B(x_mid + half_w * 0.5, cy, zc, slope_len, length, 0.26, mat, 0.0, ang, 0.0)
    # Ridge cap
    B(x_mid, cy, z_ridge + 0.14, 0.42, length + 0.16, 0.26, ridge_mat)
    # Eave fascia trims
    B(x_mid - half_w - 0.12, cy, z_eave - 0.04, 0.26, length + 0.12, 0.26, 'copper')
    B(x_mid + half_w + 0.12, cy, z_eave - 0.04, 0.26, length + 0.12, 0.26, 'copper')
    if ribs:
        y = y0 + 0.6
        while y < y1 - 0.3:
            B(x_mid - half_w * 0.5, y, zc + 0.14, slope_len - 0.15, 0.08, 0.10, 'iron', 0.0, -ang, 0.0)
            B(x_mid + half_w * 0.5, y, zc + 0.14, slope_len - 0.15, 0.08, 0.10, 'iron', 0.0, ang, 0.0)
            y += rib_step

def gable_triangle_y(y_pos, x_mid, half_w, z_eave, z_ridge, m='brick', trim_m='ivory', win=True):
    layers = 10
    dz = z_ridge - z_eave
    lh = dz / layers
    for i in range(layers):
        t = (i + 0.5) / layers
        lw = (half_w * 2.0) * (1.0 - t)
        if lw > 0.2:
            B(x_mid, y_pos, z_eave + t * dz, lw, 0.65, lh + 0.04, m)
    # Rake trim
    seg_xz(x_mid - half_w - 0.15, z_eave - 0.05, x_mid, z_ridge + 0.18, y_pos, 0.85, 0.24, trim_m)
    seg_xz(x_mid + half_w + 0.15, z_eave - 0.05, x_mid, z_ridge + 0.18, y_pos, 0.85, 0.24, trim_m)
    if win:
        face = 'N' if y_pos > 0 else 'S'
        arched_window(face, y_pos + (0.32 if y_pos > 0 else -0.32), x_mid, z_eave + 0.45, 1.10, 1.45)

def gable_triangle_x(x_pos, y_mid, half_d, z_eave, z_ridge, m='brick', trim_m='ivory', win=True):
    layers = 10
    dz = z_ridge - z_eave
    lh = dz / layers
    for i in range(layers):
        t = (i + 0.5) / layers
        ld = (half_d * 2.0) * (1.0 - t)
        if ld > 0.2:
            B(x_pos, y_mid, z_eave + t * dz, 0.65, ld, lh + 0.04, m)
    seg_yz(y_mid - half_d - 0.15, z_eave - 0.05, y_mid, z_ridge + 0.18, x_pos, 0.85, 0.24, trim_m)
    seg_yz(y_mid + half_d + 0.15, z_eave - 0.05, y_mid, z_ridge + 0.18, x_pos, 0.85, 0.24, trim_m)
    if win:
        face = 'E' if x_pos > 0 else 'W'
        arched_window(face, x_pos + (0.32 if x_pos > 0 else -0.32), y_mid, z_eave + 0.45, 1.15, 1.55)

def chimney(x, y, z_bot, z_top, w=1.05, d=1.35):
    h = z_top - z_bot
    B(x, y, z_bot + h * 0.5, w, d, h, 'brick')
    B(x, y, z_top + 0.12, w + 0.26, d + 0.26, 0.24, 'ivory')
    B(x, y, z_top + 0.34, w + 0.10, d + 0.10, 0.22, 'ivory')
    B(x, y - d * 0.22, z_top + 0.52, 0.36, 0.36, 0.24, 'stone')
    B(x, y + d * 0.22, z_top + 0.52, 0.36, 0.36, 0.24, 'stone')

def railing_x(x0, x1, y, z_bot, h=1.05, step=0.28):
    ln = x1 - x0
    cx = (x0 + x1) * 0.5
    B(cx, y, z_bot + h, ln, 0.10, 0.09, 'iron')
    B(cx, y, z_bot + 0.12, ln, 0.08, 0.07, 'iron')
    B(x0, y, z_bot + h * 0.52, 0.12, 0.12, h + 0.06, 'iron')
    B(x1, y, z_bot + h * 0.52, 0.12, 0.12, h + 0.06, 'iron')
    x = x0 + step
    while x < x1 - 0.10:
        B(x, y, z_bot + h * 0.5, 0.05, 0.05, h, 'iron')
        x += step

def railing_y(y0, y1, x, z_bot, h=1.05, step=0.28):
    ln = y1 - y0
    cy = (y0 + y1) * 0.5
    B(x, cy, z_bot + h, 0.10, ln, 0.09, 'iron')
    B(x, cy, z_bot + 0.12, 0.08, ln, 0.07, 'iron')
    B(x, y0, z_bot + h * 0.52, 0.12, 0.12, h + 0.06, 'iron')
    B(x, y1, z_bot + h * 0.52, 0.12, 0.12, h + 0.06, 'iron')
    y = y0 + step
    while y < y1 - 0.10:
        B(x, y, z_bot + h * 0.5, 0.05, 0.05, h, 'iron')
        y += step

def balcony_s(x0, x1, y_wall, z_deck, depth=1.15):
    cx = (x0 + x1) * 0.5
    w = x1 - x0
    B(cx, y_wall - depth * 0.5, z_deck, w, depth, 0.24, 'ivory')
    B(cx, y_wall - depth * 0.5, z_deck - 0.18, w + 0.16, depth + 0.14, 0.14, 'ivory')
    # Supporting brackets
    n_br = max(2, int(w / 1.4))
    for i in range(n_br + 1):
        bx = x0 + 0.25 + (w - 0.5) * i / n_br
        B(bx, y_wall - depth * 0.42, z_deck - 0.40, 0.18, depth * 0.72, 0.34, 'ivory')
    railing_x(x0 + 0.06, x1 - 0.06, y_wall - depth + 0.08, z_deck + 0.12, 1.05, 0.26)
    railing_y(y_wall - depth + 0.08, y_wall, x0 + 0.06, z_deck + 0.12, 1.05, 0.26)
    railing_y(y_wall - depth + 0.08, y_wall, x1 - 0.06, z_deck + 0.12, 1.05, 0.26)

def balcony_courtyard_e(x_wall, y0, y1, z_deck, depth=0.95):
    cy = (y0 + y1) * 0.5
    d = y1 - y0
    B(x_wall + depth * 0.5, cy, z_deck, depth, d, 0.24, 'ivory')
    B(x_wall + depth * 0.5, cy, z_deck - 0.16, depth + 0.12, d + 0.12, 0.12, 'ivory')
    n_br = max(2, int(d / 1.8))
    for i in range(n_br + 1):
        by = y0 + 0.35 + (d - 0.7) * i / n_br
        B(x_wall + depth * 0.42, by, z_deck - 0.36, depth * 0.72, 0.18, 0.30, 'ivory')
    railing_y(y0 + 0.06, y1 - 0.06, x_wall + depth - 0.08, z_deck + 0.12, 1.00, 0.30)
    railing_x(x_wall, x_wall + depth - 0.08, y0 + 0.06, z_deck + 0.12, 1.00, 0.30)
    railing_x(x_wall, x_wall + depth - 0.08, y1 - 0.06, z_deck + 0.12, 1.00, 0.30)

# ============================================================
# 1. FRONT RANGE: x = -17..17, y = -12..-4, z = 0..13.2 (ridge 16.4)
# ============================================================
FR_Y0 = -12.0
FR_Y1 = -4.0
FR_YC = -8.0
FR_D = 8.0
FR_EAVE = 13.2
FR_RIDGE = 16.4
FR_F2 = 6.2
FR_F3 = 9.75

# Ground floor piers & real through-arches across y = -12..-4
# Arch centers: -6.4, -1.2, +4.0  (clear span 3.8, r = 1.9, spring z = 3.55, apex z = 5.45)
ARCH_XS = (-6.4, -1.2, 4.0)
ARCH_R = 1.90
ARCH_SPRING = 3.55

# Solid end blocks of front range on ground floor
# Left stub + under tower: x = -17.0..-8.3
B(-12.65, FR_YC, 3.1, 8.7, FR_D, 6.2, 'brick')
B(-12.65, FR_YC, 0.32, 8.74, FR_D + 0.12, 0.64, 'stone')
# Piers between arches:
# Pier 1: -4.5..-3.1 (w=1.4)
B(-3.8, FR_YC, 3.1, 1.4, FR_D, 6.2, 'brick')
B(-3.8, FR_YC, 0.32, 1.48, FR_D + 0.12, 0.64, 'stone')
# Pier 2: 0.7..2.1 (w=1.4)
B(1.4, FR_YC, 3.1, 1.4, FR_D, 6.2, 'brick')
B(1.4, FR_YC, 0.32, 1.48, FR_D + 0.12, 0.64, 'stone')
# Right block: 5.9..17.0 (w=11.1)
B(11.45, FR_YC, 3.1, 11.1, FR_D, 6.2, 'brick')
B(11.45, FR_YC, 0.32, 11.14, FR_D + 0.12, 0.64, 'stone')

# Spandrels & barrel vaults above each through-arch (leaving real open passage z=0..arch)
for ax in ARCH_XS:
    n_sp = 16
    for i in range(n_sp):
        u0 = -ARCH_R + (2.0 * ARCH_R) * i / n_sp
        u1 = -ARCH_R + (2.0 * ARCH_R) * (i + 1) / n_sp
        um = 0.5 * (u0 + u1)
        uw = (u1 - u0) + 0.02
        z_arch = ARCH_SPRING + math.sqrt(max(0.0, ARCH_R * ARCH_R - um * um))
        sp_h = FR_F2 - z_arch
        if sp_h > 0.04:
            B(ax + um, FR_YC, z_arch + sp_h * 0.5, uw, FR_D, sp_h, 'brick')
        # Vault soffit trim on front and back
        a0 = math.pi * (n_sp - i - 1) / n_sp
        a1 = math.pi * (n_sp - i) / n_sp
        x0 = ax + math.cos(a0) * (ARCH_R + 0.08)
        z0 = ARCH_SPRING + math.sin(a0) * (ARCH_R + 0.08)
        x1 = ax + math.cos(a1) * (ARCH_R + 0.08)
        z1 = ARCH_SPRING + math.sin(a1) * (ARCH_R + 0.08)
        seg_xz(x0, z0, x1, z1, FR_Y0 - 0.12, 0.32, 0.30, 'ivory')
        seg_xz(x0, z0, x1, z1, FR_Y1 + 0.12, 0.32, 0.30, 'ivory')
    # Keystones on front & back
    B(ax, FR_Y0 - 0.18, ARCH_SPRING + ARCH_R + 0.10, 0.42, 0.36, 0.52, 'ivory')
    B(ax, FR_Y1 + 0.18, ARCH_SPRING + ARCH_R + 0.10, 0.42, 0.36, 0.52, 'ivory')
    # Ivory jamb quoins flanking the arch openings (front & back)
    for sx in (-1.0, 1.0):
        jx = ax + sx * (ARCH_R + 0.14)
        for q in range(6):
            qz = 0.78 + q * 0.50
            qw = 0.44 if (q % 2 == 0) else 0.30
            B(jx + sx * (qw * 0.18), FR_Y0 - 0.08, qz, qw, 0.28, 0.34, 'ivory')
            B(jx + sx * (qw * 0.18), FR_Y1 + 0.08, qz, qw, 0.28, 0.34, 'ivory')
        # Impost capital at spring line
        B(jx + sx * 0.10, FR_Y0 - 0.10, ARCH_SPRING, 0.54, 0.38, 0.24, 'ivory')
        B(jx + sx * 0.10, FR_Y1 + 0.10, ARCH_SPRING, 0.54, 0.38, 0.24, 'ivory')
    # Delicate iron lattice trusswork under the front/back arch curves
    for sy_arch in (FR_Y0 + 0.35, FR_Y1 - 0.35):
        seg_xz(ax - ARCH_R + 0.25, ARCH_SPRING + 0.68, ax + ARCH_R - 0.25, ARCH_SPRING + 0.68, sy_arch, 0.08, 0.08, 'iron')
        for k in (-1.1, -0.55, 0.0, 0.55, 1.1):
            zt = ARCH_SPRING + math.sqrt(max(0.05, ARCH_R * ARCH_R - k * k)) - 0.06
            seg_xz(ax + k, ARCH_SPRING + 0.68, ax + k, zt, sy_arch, 0.06, 0.06, 'iron')
        seg_xz(ax - 1.1, ARCH_SPRING + 0.68, ax - 0.55, ARCH_SPRING + 1.55, sy_arch, 0.05, 0.05, 'iron')
        seg_xz(ax + 1.1, ARCH_SPRING + 0.68, ax + 0.55, ARCH_SPRING + 1.55, sy_arch, 0.05, 0.05, 'iron')
        seg_xz(ax - 0.55, ARCH_SPRING + 0.68, ax, ARCH_SPRING + 1.80, sy_arch, 0.05, 0.05, 'iron')
        seg_xz(ax + 0.55, ARCH_SPRING + 0.68, ax, ARCH_SPRING + 1.80, sy_arch, 0.05, 0.05, 'iron')

# Upper solid stories of front range: z = 6.2..13.2
B(0.0, FR_YC, 9.7, 34.0, FR_D, 7.0, 'brick')

# Horizontal ivory belt courses & cornice on front range
for bz, bh, bd in ((6.18, 0.32, 0.36), (9.68, 0.28, 0.30), (13.05, 0.38, 0.52)):
    B(0.0, FR_Y0 - bd * 0.4, bz, 34.2, bd, bh, 'ivory')
    B(0.0, FR_Y1 + bd * 0.4, bz, 34.2, bd, bh, 'ivory')
    B(17.0 + bd * 0.4, FR_YC, bz, bd, FR_D + 0.2, bh, 'ivory')
    B(-17.0 - bd * 0.4, FR_YC, bz, bd, FR_D + 0.2, bh, 'ivory')

# Copper eave gutter band along front & back
B(0.0, FR_Y0 - 0.36, FR_EAVE + 0.04, 34.4, 0.36, 0.24, 'copper')
B(0.0, FR_Y1 + 0.36, FR_EAVE + 0.04, 34.4, 0.36, 0.24, 'copper')

# Front facade windows (central span bays between tower x=-9.2 and rotunda x=8.8)
FR_BAYS = (-7.5, -4.5, -1.5, 1.5, 4.5, 7.5)
for bx in FR_BAYS:
    # Floor 2: arched windows
    arched_window('S', FR_Y0, bx, 6.55, 1.55, 2.55)
    # Floor 3: rectangular windows
    rect_window('S', FR_Y0, bx, 10.15, 1.55, 2.25)

# Vertical pilasters on front facade between central bays
for px in (-6.0, -3.0, 0.0, 3.0, 6.0):
    B(px, FR_Y0 - 0.10, 9.7, 0.34, 0.22, 6.75, 'ivory')

# Left stub windows on front (-Y) facade (left of clock tower: x = -17..-15.0)
arched_window('S', FR_Y0, -16.0, 1.15, 1.05, 2.55)
arched_window('S', FR_Y0, -16.0, 6.55, 1.05, 2.55)
rect_window('S', FR_Y0, -16.0, 10.15, 1.05, 2.25)

# Rear (courtyard +Y) facade windows across front range
for bx in (-7.5, -4.5, -1.5, 1.5, 4.5, 7.5):
    arched_window('N', FR_Y1, bx, 6.55, 1.55, 2.55)
    rect_window('N', FR_Y1, bx, 10.15, 1.55, 2.25)
for px in (-6.0, -3.0, 0.0, 3.0, 6.0):
    B(px, FR_Y1 + 0.10, 9.7, 0.34, 0.22, 6.75, 'ivory')

# Front range East (+X) gable end (visible south of right wing, y = -12..-4)
gable_triangle_x(16.68, FR_YC, FR_D * 0.5, FR_EAVE, FR_RIDGE, 'brick', 'ivory', win=True)
arched_window('E', 17.0, -6.2, 1.15, 1.45, 2.65)
arched_window('E', 17.0, -6.2, 6.55, 1.45, 2.55)
rect_window('E', 17.0, -6.2, 10.15, 1.45, 2.25)

# Front range West (-X) gable end
gable_triangle_x(-16.68, FR_YC, FR_D * 0.5, FR_EAVE, FR_RIDGE, 'brick', 'ivory', win=True)
arched_window('W', -17.0, -6.2, 1.15, 1.45, 2.65)
arched_window('W', -17.0, -6.2, 6.55, 1.45, 2.55)
rect_window('W', -17.0, -6.2, 10.15, 1.45, 2.25)
arched_window('W', -17.0, -9.8, 1.15, 1.45, 2.65)
arched_window('W', -17.0, -9.8, 6.55, 1.45, 2.55)
rect_window('W', -17.0, -9.8, 10.15, 1.45, 2.25)

# Front range roof (slate gable with copper mid-slope band & ridge)
gable_roof_x(-17.35, 17.35, FR_YC, FR_D * 0.5 + 0.35, FR_EAVE, FR_RIDGE, 'slate', 'copper', ribs=True, rib_step=1.10)
# Copper horizontal band on front slope just below dormers
B(0.0, FR_Y0 + 1.25, 14.32, 34.4, 0.30, 0.24, 'copper')

# Two balconies on front facade above left & right arches
balcony_s(-8.7, -4.3, FR_Y0, 6.18, 1.05)
balcony_s(1.7, 6.1, FR_Y0, 6.18, 1.05)

# 3 Front Dormers with copper roofs
for dx in (-7.4, -1.5, 4.4):
    dy = FR_Y0 + 1.65
    # Dormer body
    B(dx, dy, 14.55, 2.35, 2.55, 2.15, 'brick')
    # Window on front of dormer
    B(dx, dy - 1.29, 14.50, 1.40, 0.14, 1.40, 'glass')
    B(dx, dy - 1.32, 14.50, 0.08, 0.16, 1.40, 'ivory')
    B(dx, dy - 1.32, 14.50, 1.40, 0.16, 0.08, 'ivory')
    B(dx, dy - 1.32, 13.74, 1.72, 0.24, 0.16, 'ivory')
    B(dx, dy - 1.32, 15.26, 1.72, 0.24, 0.16, 'ivory')
    B(dx - 0.78, dy - 1.32, 14.50, 0.18, 0.20, 1.54, 'ivory')
    B(dx + 0.78, dy - 1.32, 14.50, 0.18, 0.20, 1.54, 'ivory')
    # Gable pediment trim
    seg_xz(dx - 1.32, 15.55, dx, 16.52, dy - 1.28, 0.28, 0.22, 'ivory')
    seg_xz(dx + 1.32, 15.55, dx, 16.52, dy - 1.28, 0.28, 0.22, 'ivory')
    # Copper gable roof
    gable_roof_y(dy - 1.48, dy + 1.55, dx, 1.30, 15.55, 16.52, 'copper', 'copper', ribs=False)

# ============================================================
# 2. CLOCK TOWER (front-left, projecting forward -Y)
# Total height including flagpole: EXACTLY 33.84
# ============================================================
TW_X = -12.1
TW_Y = -11.9
TW_W = 5.8
TW_D = 5.8
TW_X0 = TW_X - TW_W * 0.5   # -15.0
TW_X1 = TW_X + TW_W * 0.5   # -9.2
TW_Y0 = TW_Y - TW_D * 0.5   # -14.8
TW_Y1 = TW_Y + TW_D * 0.5   # -9.0

# Stone plinth
B(TW_X, TW_Y, 0.35, TW_W + 0.28, TW_D + 0.28, 0.70, 'stone')
# Main tower brick shaft up to belfry floor (z = 0.7..20.4)
B(TW_X, TW_Y, 10.55, TW_W, TW_D, 19.70, 'brick')

# Corner quoins on all 4 corners of tower
for qx in (TW_X0 + 0.04, TW_X1 - 0.04):
    for qy in (TW_Y0 + 0.04, TW_Y1 - 0.04):
        corner_quoins(qx, qy, 0.72, 20.1, 0.52, 0.44, 0.66, 'ivory')

# Horizontal belt courses on tower
for bz, bh in ((4.25, 0.26), (8.05, 0.26), (11.85, 0.26), (15.65, 0.36), (20.18, 0.44)):
    B(TW_X, TW_Y, bz, TW_W + 0.42, TW_D + 0.42, bh, 'ivory')

# 4 stories of paired arched windows on tower
TW_ROW_ZS = (0.95, 4.75, 8.55, 12.35)
TW_OFFS = (-1.22, 1.22)
for rz in TW_ROW_ZS:
    for off in TW_OFFS:
        # Front (-Y) face: always visible
        arched_window('S', TW_Y0, TW_X + off, rz, 1.55, 2.85)
        # Left (-X) face: always visible
        arched_window('W', TW_X0, TW_Y + off, rz, 1.55, 2.85)
        # Right (+X) face: visible above front range roof / south of front range
        if rz >= 12.0 or off < 0:
            arched_window('E', TW_X1, TW_Y + off, rz, 1.55, 2.85)
        # Back (+Y) face: visible above front range ridge
        if rz >= 12.0:
            arched_window('N', TW_Y1, TW_X + off, rz, 1.55, 2.85)

# Clock Faces on ALL 4 sides centered at z = 18.0
CLK_Z = 18.0
CLK_R = 1.82
def clock_face(face, coord, u_c, z_c, r):
    # Backing dark dial + gold bezel using thin horizontal-stacked boxes/segments
    # (drum is vertical only, so build clean circular dial out of 24 radial wedges/bars)
    n_seg = 24
    # Solid inner slate dial using overlapping thin boxes rotated around the face normal
    for i in range(12):
        ang = i * 15.0
        if face == 'S':
            B(u_c, coord - 0.10, z_c, r * 1.90, 0.12, r * 0.56, 'slate', 0.0, ang, 0.0)
        elif face == 'N':
            B(u_c, coord + 0.10, z_c, r * 1.90, 0.12, r * 0.56, 'slate', 0.0, ang, 0.0)
        elif face == 'W':
            B(coord - 0.10, u_c, z_c, 0.12, r * 1.90, r * 0.56, 'slate', ang, 0.0, 0.0)
        else:
            B(coord + 0.10, u_c, z_c, 0.12, r * 1.90, r * 0.56, 'slate', ang, 0.0, 0.0)
    # Gold outer bezel ring
    for i in range(n_seg):
        a0 = 2.0 * math.pi * i / n_seg
        a1 = 2.0 * math.pi * (i + 1) / n_seg
        u0 = u_c + math.cos(a0) * r
        z0 = z_c + math.sin(a0) * r
        u1 = u_c + math.cos(a1) * r
        z1 = z_c + math.sin(a1) * r
        wall_seg(face, coord, u0, z0, u1, z1, 0.18, 0.18, 'gold', 0.15)
    # 12 Hour ticks
    for i in range(12):
        ang = math.radians(i * 30.0)
        r_in = r * (0.72 if (i % 3 == 0) else 0.80)
        r_out = r * 0.94
        tw_t = 0.09 if (i % 3 == 0) else 0.06
        wall_seg(face, coord, u_c + math.cos(ang) * r_in, z_c + math.sin(ang) * r_in,
                 u_c + math.cos(ang) * r_out, z_c + math.sin(ang) * r_out, 0.08, tw_t, 'gold', 0.17)
    # Hour hand (~10 o'clock = 150 deg) and Minute hand (~2 o'clock = 30 deg)
    ha = math.radians(148.0)
    ma = math.radians(32.0)
    wall_seg(face, coord, u_c, z_c, u_c + math.cos(ha) * (r * 0.56), z_c + math.sin(ha) * (r * 0.56), 0.10, 0.12, 'gold', 0.19)
    wall_seg(face, coord, u_c, z_c, u_c + math.cos(ma) * (r * 0.78), z_c + math.sin(ma) * (r * 0.78), 0.09, 0.08, 'gold', 0.20)
    # Center boss
    wall_box(face, coord, u_c, z_c, 0.24, 0.14, 0.24, 'gold', 0.0, 0.20)

clock_face('S', TW_Y0, TW_X, CLK_Z, CLK_R)
clock_face('N', TW_Y1, TW_X, CLK_Z, CLK_R)
clock_face('W', TW_X0, TW_Y, CLK_Z, CLK_R)
clock_face('E', TW_X1, TW_Y, CLK_Z, CLK_R)

# Open Belfry (z = 20.4..23.5)
B(TW_X, TW_Y, 20.45, TW_W + 0.55, TW_D + 0.55, 0.30, 'stone')
# Perimeter dark iron balustrade railing
railing_x(TW_X0 - 0.18, TW_X1 + 0.18, TW_Y0 - 0.18, 20.60, 1.05, 0.28)
railing_x(TW_X0 - 0.18, TW_X1 + 0.18, TW_Y1 + 0.18, 20.60, 1.05, 0.28)
railing_y(TW_Y0 - 0.18, TW_Y1 + 0.18, TW_X0 - 0.18, 20.60, 1.05, 0.28)
railing_y(TW_Y0 - 0.18, TW_Y1 + 0.18, TW_X1 + 0.18, 20.60, 1.05, 0.28)

# 4 Ivory Corner Piers of open belfry
for sx in (-1.0, 1.0):
    for sy in (-1.0, 1.0):
        px = TW_X + sx * (TW_W * 0.5 - 0.45)
        py = TW_Y + sy * (TW_D * 0.5 - 0.45)
        B(px, py, 22.05, 0.90, 0.90, 2.90, 'ivory')
        B(px, py, 20.72, 1.04, 1.04, 0.22, 'stone')
        B(px, py, 22.12, 1.04, 1.04, 0.20, 'ivory')

# Open Belfry arches on all 4 sides
BF_R = 1.98
BF_SP = 22.12
BF_TOP = 23.48
for face, coord, u_c in (('S', TW_Y0 + 0.42, TW_X), ('N', TW_Y1 - 0.42, TW_X),
                          ('W', TW_X0 + 0.42, TW_Y), ('E', TW_X1 - 0.42, TW_Y)):
    n_bf = 10
    for i in range(n_bf):
        a0 = math.pi * i / n_bf
        a1 = math.pi * (i + 1) / n_bf
        am = 0.5 * (a0 + a1)
        u_seg = u_c + math.cos(am) * BF_R
        z_seg = BF_SP + math.sin(am) * (BF_R * 0.60)
        wall_seg(face, coord,
                 u_c + math.cos(a0) * BF_R, BF_SP + math.sin(a0) * (BF_R * 0.60),
                 u_c + math.cos(a1) * BF_R, BF_SP + math.sin(a1) * (BF_R * 0.60),
                 0.68, 0.22, 'ivory', 0.0)
        sp_h = BF_TOP - z_seg
        if sp_h > 0.05:
            wall_box(face, coord, u_seg, z_seg + sp_h * 0.5, (2.0 * BF_R / n_bf) * 1.12, 0.68, sp_h, 'ivory', 0.0, 0.0)

# Hanging Gold Bell inside open belfry
B(TW_X, TW_Y, 22.95, 0.42, TW_D - 1.2, 0.32, 'wood')
D(TW_X, TW_Y, 22.72, 0.48, 0.36, 0.32, 20, 'gold')
D(TW_X, TW_Y, 22.22, 0.62, 0.46, 0.72, 20, 'gold')
D(TW_X, TW_Y, 21.62, 0.96, 0.60, 0.52, 24, 'gold')
D(TW_X, TW_Y, 21.28, 1.06, 0.96, 0.18, 24, 'gold')
D(TW_X, TW_Y, 21.14, 0.20, 0.20, 0.24, 12, 'iron')

# Belfry cornice & wide square flared copper roof (z = 23.45..25.60)
B(TW_X, TW_Y, 23.56, TW_W + 1.12, TW_D + 1.12, 0.28, 'slate')
D(TW_X, TW_Y, 24.62, 4.92, 2.55, 1.98, 4, 'copper', phase=45.0)
# Slate eave lip
D(TW_X, TW_Y, 23.72, 5.02, 4.86, 0.18, 4, 'slate', phase=45.0)

# Octagonal Ivory Drum (z = 25.60..27.15)
D(TW_X, TW_Y, 25.68, 2.18, 2.18, 0.20, 8, 'slate', phase=22.5)
D(TW_X, TW_Y, 26.42, 2.04, 2.04, 1.32, 8, 'ivory', phase=22.5)
D(TW_X, TW_Y, 27.12, 2.18, 2.18, 0.22, 8, 'copper', phase=22.5)

# Octagonal Copper Spire (z = 27.20..31.78)
D(TW_X, TW_Y, 29.49, 2.12, 0.10, 4.58, 8, 'copper', phase=22.5)

# Gold collar, orb & flagpole reaching EXACTLY z = 33.84
D(TW_X, TW_Y, 31.86, 0.28, 0.24, 0.24, 12, 'gold')
D(TW_X, TW_Y, 32.08, 0.24, 0.18, 0.24, 12, 'gold')
D(TW_X, TW_Y, 32.22, 0.18, 0.06, 0.14, 12, 'gold')
# Flagpole: bottom 32.10, top EXACTLY 33.84 -> height = 1.74, center = 32.97
D(TW_X, TW_Y, 32.97, 0.055, 0.045, 1.74, 8, 'iron')
# Red Flag flying toward +X
B(TW_X + 0.78, TW_Y, 33.24, 1.48, 0.08, 0.56, 'red')
B(TW_X + 0.05, TW_Y, 33.24, 0.12, 0.12, 0.62, 'gold')

# ============================================================
# 3. ROTUNDA (front-right corner: center 12.9, -12.0, r=4.1)
# ============================================================
RT_X = 12.9
RT_Y = -12.0
RT_R = 4.10

# Plinth & main brick drum
D(RT_X, RT_Y, 0.35, RT_R + 0.26, RT_R + 0.26, 0.70, 32, 'stone')
D(RT_X, RT_Y, 7.25, RT_R, RT_R, 13.10, 32, 'brick')

# Horizontal belt courses & cornice on rotunda
for bz, bh, dr in ((0.76, 0.20, 0.24), (4.65, 0.24, 0.22), (8.70, 0.24, 0.22),
                   (12.85, 0.28, 0.26), (13.82, 0.34, 0.38)):
    D(RT_X, RT_Y, bz, RT_R + dr, RT_R + dr, bh, 32, 'ivory')
D(RT_X, RT_Y, 14.12, RT_R + 0.42, RT_R + 0.38, 0.28, 32, 'slate')

# Radial arched windows on exposed exterior arc of rotunda (3 floors)
# Angles from -200 deg (WSW facing -X/-Y) around -90 (front -Y) to +25 deg (ENE)
RT_ANGLES = (-168.0, -142.0, -116.0, -90.0, -64.0, -38.0, -12.0, 14.0)
for deg in RT_ANGLES:
    ang = math.radians(deg)
    ca = math.cos(ang)
    sa = math.sin(ang)
    nx = RT_X + ca * (RT_R + 0.04)
    ny = RT_Y + sa * (RT_R + 0.04)
    rz = deg + 90.0
    # Pilaster just before window
    pang = math.radians(deg - 13.0)
    px = RT_X + math.cos(pang) * (RT_R + 0.06)
    py = RT_Y + math.sin(pang) * (RT_R + 0.06)
    B(px, py, 7.25, 0.26, 0.22, 12.90, 'ivory', 0.0, 0.0, deg - 13.0 + 90.0)
    for wz_bot in (1.15, 5.20, 9.25):
        wh = 2.65
        ww = 1.28
        zc = wz_bot + wh * 0.5
        # Glass pane
        B(nx, ny, zc, ww, 0.14, wh * 0.86, 'glass', 0.0, 0.0, rz)
        # Ivory frame, sill, lintel/arch cap, mullions
        B(nx + ca * 0.07, ny + sa * 0.07, wz_bot - 0.08, ww + 0.28, 0.22, 0.18, 'ivory', 0.0, 0.0, rz)
        B(nx + ca * 0.06, ny + sa * 0.06, wz_bot + wh - 0.12, ww + 0.20, 0.20, 0.24, 'ivory', 0.0, 0.0, rz)
        B(nx + ca * 0.06, ny + sa * 0.06, wz_bot + wh + 0.06, ww * 0.65, 0.22, 0.22, 'ivory', 0.0, 0.0, rz)
        B(nx + ca * 0.05, ny + sa * 0.05, zc, 0.08, 0.16, wh * 0.86, 'ivory', 0.0, 0.0, rz)
        B(nx + ca * 0.05, ny + sa * 0.05, wz_bot + wh * 0.58, ww, 0.16, 0.08, 'ivory', 0.0, 0.0, rz)
        # Side jambs
        tx = -sa * (ww * 0.5 + 0.07)
        ty = ca * (ww * 0.5 + 0.07)
        B(nx + ca * 0.05 + tx, ny + sa * 0.05 + ty, zc - 0.06, 0.14, 0.18, wh * 0.88, 'ivory', 0.0, 0.0, rz)
        B(nx + ca * 0.05 - tx, ny + sa * 0.05 - ty, zc - 0.06, 0.14, 0.18, wh * 0.88, 'ivory', 0.0, 0.0, rz)

# Copper Dome (stacked smooth frustum rings following cosine curve)
DOME_Z0 = 14.24
DOME_H = 4.20
DOME_N = 14
for i in range(DOME_N):
    t0 = (math.pi * 0.45) * i / DOME_N
    t1 = (math.pi * 0.45) * (i + 1) / DOME_N
    r0 = (RT_R + 0.22) * math.cos(t0)
    r1 = (RT_R + 0.22) * math.cos(t1)
    z0 = DOME_Z0 + DOME_H * math.sin(t0)
    z1 = DOME_Z0 + DOME_H * math.sin(t1)
    if r0 > 0.2 and r1 > 0.15 and z1 > z0 + 0.02:
        D(RT_X, RT_Y, (z0 + z1) * 0.5, r0, r1, (z1 - z0) + 0.02, 32, 'copper')

# Rotunda Lantern / Cupola
D(RT_X, RT_Y, 18.52, 1.02, 1.02, 0.24, 16, 'gold')
D(RT_X, RT_Y, 19.16, 0.88, 0.88, 1.08, 12, 'slate')
D(RT_X, RT_Y, 19.78, 1.06, 1.06, 0.18, 12, 'gold')
D(RT_X, RT_Y, 20.28, 1.12, 0.14, 0.86, 12, 'slate')
D(RT_X, RT_Y, 20.86, 0.16, 0.06, 0.34, 10, 'gold')

# ============================================================
# 4. LEFT WING (West / -X side — LONGER: x=-17.0..-8.6, y=-4.0..18.0)
# ============================================================
LW_X0 = -17.0
LW_X1 = -8.6
LW_XC = -12.8
LW_W = 8.4
LW_Y0 = -4.0
LW_Y1 = 18.0
LW_YC = 7.0
LW_D = 22.0
LW_EAVE = 10.2
LW_RIDGE = 13.4

B(LW_XC, LW_YC, 5.1, LW_W, LW_D, 10.2, 'brick')
B(LW_XC, LW_YC, 0.32, LW_W + 0.16, LW_D + 0.16, 0.64, 'stone')
# Corner quoins at north end of left wing
corner_quoins(LW_X0 + 0.05, LW_Y1 - 0.05, 0.65, 10.0, 0.46, 0.42, 0.64, 'ivory')
corner_quoins(LW_X1 - 0.05, LW_Y1 - 0.05, 0.65, 10.0, 0.46, 0.42, 0.64, 'ivory')

# Belt courses & cornice
for bz, bh, bd in ((4.05, 0.24, 0.28), (7.15, 0.24, 0.28), (10.06, 0.34, 0.42)):
    B(LW_X0 - bd * 0.4, LW_YC, bz, bd, LW_D + 0.2, bh, 'ivory')
    B(LW_X1 + bd * 0.4, LW_YC, bz, bd, LW_D + 0.2, bh, 'ivory')
    B(LW_XC, LW_Y1 + bd * 0.4, bz, LW_W + 0.2, bd, bh, 'ivory')

# Left wing windows (outer -X, courtyard +X, rear +Y)
LW_BAYS_Y = (-1.2, 2.2, 5.6, 9.0, 12.4, 15.8)
for by in LW_BAYS_Y:
    arched_window('W', LW_X0, by, 1.05, 1.50, 2.55)
    rect_window('W', LW_X0, by, 4.55, 1.50, 2.15)
    rect_window('W', LW_X0, by, 7.60, 1.50, 2.05)
    # Skip courtyard windows right behind the glass bridge (y=2.8..6.4, upper floors)
    arched_window('E', LW_X1, by, 1.05, 1.50, 2.55)
    if by < 2.2 or by > 7.0:
        rect_window('E', LW_X1, by, 4.55, 1.50, 2.15)
        rect_window('E', LW_X1, by, 7.60, 1.50, 2.05)

# Rear (+Y) gable wall windows of left wing
for bx in (-14.7, -10.9):
    arched_window('N', LW_Y1, bx, 1.05, 1.55, 2.55)
    rect_window('N', LW_Y1, bx, 4.55, 1.55, 2.15)
    rect_window('N', LW_Y1, bx, 7.60, 1.55, 2.05)

gable_triangle_y(LW_Y1 - 0.32, LW_XC, LW_W * 0.5, LW_EAVE, LW_RIDGE, 'brick', 'ivory', win=True)
gable_roof_y(LW_Y0 - 0.35, LW_Y1 + 0.35, LW_XC, LW_W * 0.5 + 0.35, LW_EAVE, LW_RIDGE, 'slate', 'copper', ribs=True, rib_step=1.15)

# 2 Chimneys on left wing (east slope, matching top plan!)
chimney(-11.4, 0.2, 11.4, 14.3, 1.05, 1.40)
chimney(-11.4, 12.6, 11.4, 14.3, 1.05, 1.40)

# Courtyard balconies on inner (+X) face of left wing (south & north of glass bridge)
balcony_courtyard_e(LW_X1, -2.8, 2.4, 6.85, 0.90)
balcony_courtyard_e(LW_X1, 6.8, 16.4, 6.85, 0.90)

# ============================================================
# 5. RIGHT WING (East / +X side — SHORTER: x=8.6..17.0, y=-4.0..10.0)
# ============================================================
RW_X0 = 8.6
RW_X1 = 17.0
RW_XC = 12.8
RW_W = 8.4
RW_Y0 = -4.0
RW_Y1 = 10.0
RW_YC = 3.0
RW_D = 14.0
RW_EAVE = 10.2
RW_RIDGE = 13.4

B(RW_XC, RW_YC, 5.1, RW_W, RW_D, 10.2, 'brick')
B(RW_XC, RW_YC, 0.32, RW_W + 0.16, RW_D + 0.16, 0.64, 'stone')
corner_quoins(RW_X0 + 0.05, RW_Y1 - 0.05, 0.65, 10.0, 0.46, 0.42, 0.64, 'ivory')
corner_quoins(RW_X1 - 0.05, RW_Y1 - 0.05, 0.65, 10.0, 0.46, 0.42, 0.64, 'ivory')

for bz, bh, bd in ((4.05, 0.24, 0.28), (7.15, 0.24, 0.28), (10.06, 0.34, 0.42)):
    B(RW_X0 - bd * 0.4, RW_YC, bz, bd, RW_D + 0.2, bh, 'ivory')
    B(RW_X1 + bd * 0.4, RW_YC, bz, bd, RW_D + 0.2, bh, 'ivory')
    B(RW_XC, RW_Y1 + bd * 0.4, bz, RW_W + 0.2, bd, bh, 'ivory')

# Right wing windows (outer +X, courtyard -X, rear +Y)
RW_BAYS_Y = (-1.2, 2.2, 5.6, 8.6)
for by in RW_BAYS_Y:
    arched_window('E', RW_X1, by, 1.05, 1.50, 2.55)
    rect_window('E', RW_X1, by, 4.55, 1.50, 2.15)
    rect_window('E', RW_X1, by, 7.60, 1.50, 2.05)
    arched_window('W', RW_X0, by, 1.05, 1.50, 2.55)
    if by < 2.2 or by > 7.0:
        rect_window('W', RW_X0, by, 4.55, 1.50, 2.15)
        rect_window('W', RW_X0, by, 7.60, 1.50, 2.05)

for bx in (10.9, 14.7):
    arched_window('N', RW_Y1, bx, 1.05, 1.55, 2.55)
    rect_window('N', RW_Y1, bx, 4.55, 1.55, 2.15)
    rect_window('N', RW_Y1, bx, 7.60, 1.55, 2.05)

gable_triangle_y(RW_Y1 - 0.32, RW_XC, RW_W * 0.5, RW_EAVE, RW_RIDGE, 'brick', 'copper', win=True)
gable_roof_y(RW_Y0 - 0.35, RW_Y1 + 0.35, RW_XC, RW_W * 0.5 + 0.35, RW_EAVE, RW_RIDGE, 'slate', 'copper', ribs=True, rib_step=1.15)

# 2 Chimneys on right wing (east slope, matching top plan!)
chimney(14.3, -1.2, 11.4, 14.3, 1.05, 1.40)
chimney(14.3, 6.2, 11.4, 14.3, 1.05, 1.40)

# ============================================================
# 6. GLASS BRIDGE (spanning x = -8.6..8.6 at y = 2.8..6.4)
# ============================================================
BR_X0 = -8.6
BR_X1 = 8.6
BR_XC = 0.0
BR_LEN = 17.2
BR_Y0 = 2.8
BR_Y1 = 6.4
BR_YC = 4.6
BR_D = 3.6
BR_R = BR_D * 0.5   # 1.8
BR_DECK = 6.85
BR_WALL_TOP = 9.35

# Floor deck & lower chord of truss
B(BR_XC, BR_YC, BR_DECK, BR_LEN, BR_D + 0.16, 0.22, 'iron')
B(BR_XC, BR_YC, BR_DECK + 0.12, BR_LEN, BR_D - 0.24, 0.10, 'wood')
B(BR_XC, BR_Y0 + 0.10, BR_DECK - 1.05, BR_LEN, 0.16, 0.16, 'iron')
B(BR_XC, BR_Y1 - 0.10, BR_DECK - 1.05, BR_LEN, 0.16, 0.16, 'iron')

# Side glass panels & top eave beams
B(BR_XC, BR_Y0 + 0.08, (BR_DECK + BR_WALL_TOP) * 0.5, BR_LEN, 0.09, BR_WALL_TOP - BR_DECK, 'glass')
B(BR_XC, BR_Y1 - 0.08, (BR_DECK + BR_WALL_TOP) * 0.5, BR_LEN, 0.09, BR_WALL_TOP - BR_DECK, 'glass')
B(BR_XC, BR_Y0 + 0.06, BR_WALL_TOP, BR_LEN, 0.22, 0.22, 'copper')
B(BR_XC, BR_Y1 - 0.06, BR_WALL_TOP, BR_LEN, 0.22, 0.22, 'copper')
# Mid-height horizontal transom bars
B(BR_XC, BR_Y0 + 0.04, BR_DECK + 1.25, BR_LEN, 0.14, 0.08, 'copper')
B(BR_XC, BR_Y1 - 0.04, BR_DECK + 1.25, BR_LEN, 0.14, 0.08, 'copper')

# Barrel-vault glass roof panels + longitudinal iron purlins
N_VAULT = 10
for j in range(N_VAULT):
    a0 = math.pi * j / N_VAULT
    a1 = math.pi * (j + 1) / N_VAULT
    am = 0.5 * (a0 + a1)
    y0 = BR_YC - math.cos(a0) * BR_R
    z0 = BR_WALL_TOP + math.sin(a0) * BR_R
    y1 = BR_YC - math.cos(a1) * BR_R
    z1 = BR_WALL_TOP + math.sin(a1) * BR_R
    dy = y1 - y0
    dz = z1 - z0
    ln = math.sqrt(dy * dy + dz * dz)
    rx = math.degrees(math.atan2(dz, dy))
    B(BR_XC, (y0 + y1) * 0.5, (z0 + z1) * 0.5, BR_LEN, ln + 0.02, 0.09, 'glass', rx, 0.0, 0.0)
    # Longitudinal purlin
    if j > 0:
        B(BR_XC, y0, z0, BR_LEN, 0.08, 0.08, 'iron')

# Transverse steel/copper structural ribs & lower diagonal X-trusses
N_BAYS = 14
bay_w = BR_LEN / N_BAYS
for i in range(N_BAYS + 1):
    rx_p = BR_X0 + i * bay_w
    # Vertical side mullions
    B(rx_p, BR_Y0 + 0.05, (BR_DECK + BR_WALL_TOP) * 0.5, 0.12, 0.18, BR_WALL_TOP - BR_DECK + 0.10, 'copper')
    B(rx_p, BR_Y1 - 0.05, (BR_DECK + BR_WALL_TOP) * 0.5, 0.12, 0.18, BR_WALL_TOP - BR_DECK + 0.10, 'copper')
    # Vertical truss posts under deck
    B(rx_p, BR_Y0 + 0.10, BR_DECK - 0.52, 0.12, 0.14, 1.08, 'iron')
    B(rx_p, BR_Y1 - 0.10, BR_DECK - 0.52, 0.12, 0.14, 1.08, 'iron')
    # Arched roof rib
    for j in range(N_VAULT):
        a0 = math.pi * j / N_VAULT
        a1 = math.pi * (j + 1) / N_VAULT
        y0 = BR_YC - math.cos(a0) * (BR_R + 0.03)
        z0 = BR_WALL_TOP + math.sin(a0) * (BR_R + 0.03)
        y1 = BR_YC - math.cos(a1) * (BR_R + 0.03)
        z1 = BR_WALL_TOP + math.sin(a1) * (BR_R + 0.03)
        seg_yz(y0, z0, y1, z1, rx_p, 0.12, 0.12, 'copper')
    # Diagonal X-brace in lower truss
    if i < N_BAYS:
        x_next = rx_p + bay_w
        for ty in (BR_Y0 + 0.10, BR_Y1 - 0.10):
            seg_xz(rx_p, BR_DECK - 1.05, x_next, BR_DECK - 0.06, ty, 0.10, 0.08, 'iron')
            seg_xz(rx_p, BR_DECK - 0.06, x_next, BR_DECK - 1.05, ty, 0.10, 0.08, 'iron')

# ============================================================
# 7. SPIRAL STAIRCASE (in courtyard, inner face of right wing, north of bridge)
# Visible peeking through Arch 3 from the front!
# ============================================================
ST_X = 6.55
ST_Y = 8.25
ST_R = 1.92
ST_Z0 = 0.0
ST_Z1 = BR_DECK  # 6.85

# Central iron column + plinth + finial cap
D(ST_X, ST_Y, 0.20, 0.42, 0.36, 0.40, 12, 'stone')
D(ST_X, ST_Y, (ST_Z1 + 0.85) * 0.5, 0.22, 0.22, ST_Z1 + 0.85, 16, 'iron')
D(ST_X, ST_Y, ST_Z1 + 0.96, 0.28, 0.12, 0.22, 12, 'copper')

# Top circular landing ring/platform & connector to bridge/wing
D(ST_X, ST_Y, ST_Z1 - 0.08, ST_R + 0.05, ST_R + 0.05, 0.16, 24, 'wood')
# Connector bridge to right wing & north side of glass bridge
B(7.65, ST_Y, ST_Z1 - 0.08, 2.20, 1.55, 0.18, 'wood')
B(ST_X, 7.15, ST_Z1 - 0.08, 1.85, 1.60, 0.18, 'wood')
# Support iron column under landing edge
D(ST_X - 1.65, 6.95, (ST_Z1 - 0.16) * 0.5, 0.14, 0.14, ST_Z1 - 0.16, 10, 'iron')

# Helical wooden treads, risers, balusters & iron handrail
N_STEPS = 34
TOTAL_TURNS = 1.45
prev_hx = None
prev_hy = None
prev_hz = None
for i in range(N_STEPS):
    t = i / (N_STEPS - 1)
    ang_deg = 210.0 + t * 360.0 * TOTAL_TURNS
    ang = math.radians(ang_deg)
    ca = math.cos(ang)
    sa = math.sin(ang)
    sz = 0.20 + t * (ST_Z1 - 0.24)
    # Tread plank (radial from center to outer edge)
    tx = ST_X + ca * (ST_R * 0.54)
    ty = ST_Y + sa * (ST_R * 0.54)
    B(tx, ty, sz, ST_R * 0.92, 0.54, 0.14, 'wood', 0.0, 0.0, ang_deg)
    # Outer vertical baluster
    bx = ST_X + ca * (ST_R - 0.08)
    by = ST_Y + sa * (ST_R - 0.08)
    B(bx, by, sz + 0.56, 0.06, 0.06, 1.04, 'iron')
    # Handrail segment
    hz = sz + 1.06
    if prev_hx is not None:
        dx = bx - prev_hx
        dy = by - prev_hy
        dz = hz - prev_hz
        ln = math.sqrt(dx * dx + dy * dy + dz * dz)
        h_xy = math.sqrt(dx * dx + dy * dy)
        rz_s = math.degrees(math.atan2(dy, dx))
        ry_s = -math.degrees(math.atan2(dz, h_xy))
        B((bx + prev_hx) * 0.5, (by + prev_hy) * 0.5, (hz + prev_hz) * 0.5, ln + 0.04, 0.10, 0.10, 'iron', 0.0, ry_s, rz_s)
    prev_hx = bx
    prev_hy = by
    prev_hz = hz

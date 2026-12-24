# Meridian Court - court03.py
# Procedural 3D reconstruction using only box() and drum() primitives.

PI = math.pi
TAU = 2.0 * PI

# --- Helper primitives ---

def box_b(x, y, z0, w, d, h, m, rx=0, ry=0, rz=0):
    box(x, y, z0 + h * 0.5, w, d, h, m, rx, ry, rz)

def drum_b(x, y, z0, r0, r1, h, n, m, phase=0):
    drum(x, y, z0 + h * 0.5, r0, r1, h, n, m, phase)

def quoins_corner(cx, cy, z0, z1, size=0.52, step=0.44):
    """Alternating ivory stone quoins along a vertical corner."""
    z = z0
    idx = 0
    while z + step <= z1 + 0.01:
        w = size * (1.28 if idx % 2 == 0 else 0.88)
        d = size * (0.88 if idx % 2 == 0 else 1.28)
        box_b(cx, cy, z, w, d, step * 0.86, 'ivory')
        z += step
        idx += 1

def arched_window(x, y, z0, w, h, normal_axis, sign, depth=0.22):
    """Arched window with ivory surround, glass pane, iron mullions, and keystone.
    normal_axis: 'y' for front/back walls, 'x' for left/right walls.
    sign: -1 for -Y/-X face, +1 for +Y/+X face.
    """
    arch_r = w * 0.44
    rect_h = max(0.3, h - arch_r)
    out = sign * depth * 0.5
    if normal_axis == 'y':
        # Frame backing / sill
        box_b(x, y + out, z0 - 0.12, w + 0.28, depth + 0.14, 0.14, 'ivory')
        box_b(x, y + out * 0.55, z0, w + 0.20, depth * 0.7, rect_h, 'ivory')
        # Glass pane
        box_b(x, y + out * 0.85, z0 + 0.08, w - 0.12, 0.06, rect_h - 0.08, 'glass')
        # Mullions
        box_b(x, y + out * 0.98, z0 + 0.08, 0.06, 0.05, rect_h - 0.08, 'iron')
        box_b(x, y + out * 0.98, z0 + rect_h * 0.52, w - 0.10, 0.05, 0.06, 'iron')
        # Semicircular arch segments
        cy = z0 + rect_h
        segs = 7
        for i in range(segs):
            a0 = PI * i / segs
            a1 = PI * (i + 1) / segs
            am = 0.5 * (a0 + a1)
            seg_len = arch_r * (a1 - a0) * 1.15
            sx = x + math.cos(am) * (arch_r + 0.08)
            sz = cy + math.sin(am) * (arch_r + 0.08)
            deg = math.degrees(am - PI * 0.5)
            box(sx, y + out * 0.65, sz, seg_len, depth * 0.85, 0.18, 'ivory', 0, -deg, 0)
            # Inner glass fill
            gx = x + math.cos(am) * (arch_r * 0.52)
            gz = cy + math.sin(am) * (arch_r * 0.52)
            box(gx, y + out * 0.85, gz, arch_r * 0.55, 0.05, arch_r * 0.55, 'glass', 0, -deg, 0)
        # Keystone
        box(x, y + out * 1.05, cy + arch_r + 0.12, 0.22, depth * 0.9, 0.28, 'ivory')
    else:
        box_b(x + out, y, z0 - 0.12, depth + 0.14, w + 0.28, 0.14, 'ivory')
        box_b(x + out * 0.55, y, z0, depth * 0.7, w + 0.20, rect_h, 'ivory')
        box_b(x + out * 0.85, y, z0 + 0.08, 0.06, w - 0.12, rect_h - 0.08, 'glass')
        box_b(x + out * 0.98, y, z0 + 0.08, 0.05, 0.06, rect_h - 0.08, 'iron')
        box_b(x + out * 0.98, y, z0 + rect_h * 0.52, 0.05, w - 0.10, 0.06, 'iron')
        cy = z0 + rect_h
        segs = 7
        for i in range(segs):
            a0 = PI * i / segs
            a1 = PI * (i + 1) / segs
            am = 0.5 * (a0 + a1)
            seg_len = arch_r * (a1 - a0) * 1.15
            sy = y + math.cos(am) * (arch_r + 0.08)
            sz = cy + math.sin(am) * (arch_r + 0.08)
            deg = math.degrees(am - PI * 0.5)
            box(x + out * 0.65, sy, sz, depth * 0.85, seg_len, 0.18, 'ivory', deg, 0, 0)
            gy = y + math.cos(am) * (arch_r * 0.52)
            gz = cy + math.sin(am) * (arch_r * 0.52)
            box(x + out * 0.85, gy, gz, 0.05, arch_r * 0.55, arch_r * 0.55, 'glass', deg, 0, 0)
        box(x + out * 1.05, y, cy + arch_r + 0.12, depth * 0.9, 0.22, 0.28, 'ivory')

def rect_window(x, y, z0, w, h, normal_axis, sign, depth=0.22):
    """Rectangular sash window with ivory surround, sill, lintel, glass, iron mullions."""
    out = sign * depth * 0.5
    if normal_axis == 'y':
        box_b(x, y + out, z0 - 0.12, w + 0.28, depth + 0.14, 0.14, 'ivory')
        box_b(x, y + out, z0 + h, w + 0.28, depth + 0.14, 0.18, 'ivory')
        box_b(x, y + out * 0.55, z0, w + 0.20, depth * 0.7, h, 'ivory')
        box_b(x, y + out * 0.85, z0 + 0.06, w - 0.12, 0.06, h - 0.12, 'glass')
        box_b(x, y + out * 0.98, z0 + 0.06, 0.06, 0.05, h - 0.12, 'iron')
        box_b(x, y + out * 0.98, z0 + h * 0.52, w - 0.10, 0.05, 0.06, 'iron')
    else:
        box_b(x + out, y, z0 - 0.12, depth + 0.14, w + 0.28, 0.14, 'ivory')
        box_b(x + out, y, z0 + h, depth + 0.14, w + 0.28, 0.18, 'ivory')
        box_b(x + out * 0.55, y, z0, depth * 0.7, w + 0.20, h, 'ivory')
        box_b(x + out * 0.85, y, z0 + 0.06, 0.06, w - 0.12, h - 0.12, 'glass')
        box_b(x + out * 0.98, y, z0 + 0.06, 0.05, 0.06, h - 0.12, 'iron')
        box_b(x + out * 0.98, y, z0 + h * 0.52, 0.05, w - 0.10, 0.06, 'iron')

def railing_y(x0, x1, y, z0, h=0.95, step=0.28):
    """Iron railing running along X at fixed Y."""
    w = x1 - x0
    cx = 0.5 * (x0 + x1)
    box_b(cx, y, z0 + h - 0.06, w, 0.08, 0.07, 'iron')
    box_b(cx, y, z0 + 0.06, w, 0.07, 0.06, 'iron')
    n = max(2, int(w / step))
    for i in range(n + 1):
        px = x0 + w * i / n
        box_b(px, y, z0, 0.05, 0.05, h, 'iron')

def railing_x(y0, y1, x, z0, h=0.95, step=0.28):
    """Iron railing running along Y at fixed X."""
    d = y1 - y0
    cy = 0.5 * (y0 + y1)
    box_b(x, cy, z0 + h - 0.06, 0.08, d, 0.07, 'iron')
    box_b(x, cy, z0 + 0.06, 0.07, d, 0.06, 'iron')
    n = max(2, int(d / step))
    for i in range(n + 1):
        py = y0 + d * i / n
        box_b(x, py, z0, 0.05, 0.05, h, 'iron')

def balcony(cx, cy, z0, w, d, normal_axis, sign):
    """Stone/ivory balcony slab with black iron railing."""
    box_b(cx, cy, z0 - 0.22, w, d, 0.24, 'ivory')
    box_b(cx, cy, z0 - 0.30, w - 0.2, d - 0.15, 0.10, 'stone')
    if normal_axis == 'y':
        fy = cy + sign * (d * 0.5 - 0.06)
        railing_y(cx - w * 0.5 + 0.06, cx + w * 0.5 - 0.06, fy, z0 + 0.02, 0.92, 0.26)
        railing_x(cy - d * 0.5 + 0.06, cy + d * 0.5 - 0.06, cx - w * 0.5 + 0.06, z0 + 0.02, 0.92, 0.26)
        railing_x(cy - d * 0.5 + 0.06, cy + d * 0.5 - 0.06, cx + w * 0.5 - 0.06, z0 + 0.02, 0.92, 0.26)
    else:
        fx = cx + sign * (w * 0.5 - 0.06)
        railing_x(cy - d * 0.5 + 0.06, cy + d * 0.5 - 0.06, fx, z0 + 0.02, 0.92, 0.26)
        railing_y(cx - w * 0.5 + 0.06, cx + w * 0.5 - 0.06, cy - d * 0.5 + 0.06, z0 + 0.02, 0.92, 0.26)
        railing_y(cx - w * 0.5 + 0.06, cx + w * 0.5 - 0.06, cy + d * 0.5 - 0.06, z0 + 0.02, 0.92, 0.26)

def pitched_roof_x(x0, x1, y0, y1, z0, ridge_h, mat='slate', ridge_mat='copper'):
    """Gabled pitched roof with ridge running along X."""
    w = x1 - x0
    d = y1 - y0
    cx = 0.5 * (x0 + x1)
    cy = 0.5 * (y0 + y1)
    half_d = d * 0.5
    slope_len = math.sqrt(half_d * half_d + ridge_h * ridge_h) + 0.25
    ang = math.degrees(math.atan2(ridge_h, half_d))
    thick = 0.28
    # South slope (-Y)
    box(cx, cy - half_d * 0.5, z0 + ridge_h * 0.5, w + 0.35, slope_len, thick, mat, ang, 0, 0)
    # North slope (+Y)
    box(cx, cy + half_d * 0.5, z0 + ridge_h * 0.5, w + 0.35, slope_len, thick, mat, -ang, 0, 0)
    # Copper ridge cap
    box_b(cx, cy, z0 + ridge_h - 0.05, w + 0.45, 0.34, 0.26, ridge_mat)
    # Slate seam ribs
    n_ribs = max(4, int(w / 1.2))
    for i in range(n_ribs + 1):
        rx = x0 + w * i / n_ribs
        box(rx, cy - half_d * 0.5, z0 + ridge_h * 0.5 + 0.14, 0.07, slope_len - 0.1, 0.08, ridge_mat if i == 0 or i == n_ribs else 'iron', ang, 0, 0)
        box(rx, cy + half_d * 0.5, z0 + ridge_h * 0.5 + 0.14, 0.07, slope_len - 0.1, 0.08, ridge_mat if i == 0 or i == n_ribs else 'iron', -ang, 0, 0)

def pitched_roof_y(x0, x1, y0, y1, z0, ridge_h, mat='slate', ridge_mat='copper'):
    """Gabled pitched roof with ridge running along Y."""
    w = x1 - x0
    d = y1 - y0
    cx = 0.5 * (x0 + x1)
    cy = 0.5 * (y0 + y1)
    half_w = w * 0.5
    slope_len = math.sqrt(half_w * half_w + ridge_h * ridge_h) + 0.25
    ang = math.degrees(math.atan2(ridge_h, half_w))
    thick = 0.28
    # West slope (-X)
    box(cx - half_w * 0.5, cy, z0 + ridge_h * 0.5, slope_len, d + 0.35, thick, mat, 0, -ang, 0)
    # East slope (+X)
    box(cx + half_w * 0.5, cy, z0 + ridge_h * 0.5, slope_len, d + 0.35, thick, mat, 0, ang, 0)
    # Copper ridge cap
    box_b(cx, cy, z0 + ridge_h - 0.05, 0.34, d + 0.45, 0.26, ridge_mat)
    # Standing seam ribs
    n_ribs = max(4, int(d / 1.25))
    for i in range(n_ribs + 1):
        ry = y0 + d * i / n_ribs
        box(cx - half_w * 0.5, ry, z0 + ridge_h * 0.5 + 0.14, slope_len - 0.1, 0.07, 0.08, 'iron', 0, -ang, 0)
        box(cx + half_w * 0.5, ry, z0 + ridge_h * 0.5 + 0.14, slope_len - 0.1, 0.07, 0.08, 'iron', 0, ang, 0)

def chimney(cx, cy, z0, h=3.2):
    """Brick chimney stack with ivory stone cap."""
    box_b(cx, cy, z0, 1.35, 1.35, h, 'brick')
    box_b(cx, cy, z0 + h, 1.62, 1.62, 0.28, 'ivory')
    box_b(cx, cy, z0 + h + 0.28, 1.15, 1.15, 0.22, 'stone')

def dormer_front(cx, y_front, z0, w=2.2, h=2.1, d=2.6):
    """Front-facing roof dormer with copper pitched roof and 2x2 glass window."""
    box_b(cx, y_front + d * 0.5, z0, w, d, h, 'brick')
    # Front face ivory trim & window
    box_b(cx, y_front - 0.05, z0, w + 0.18, 0.16, h + 0.10, 'ivory')
    rect_window(cx, y_front - 0.10, z0 + 0.30, w * 0.62, h * 0.66, 'y', -1, 0.18)
    # Pitched copper roof
    half_w = w * 0.5 + 0.22
    roof_h = 0.85
    slope_len = math.sqrt(half_w * half_w + roof_h * roof_h)
    ang = math.degrees(math.atan2(roof_h, half_w))
    box(cx - half_w * 0.5, y_front + d * 0.5 - 0.15, z0 + h + roof_h * 0.5, slope_len, d + 0.55, 0.16, 'copper', 0, -ang, 0)
    box(cx + half_w * 0.5, y_front + d * 0.5 - 0.15, z0 + h + roof_h * 0.5, slope_len, d + 0.55, 0.16, 'copper', 0, ang, 0)
    # Triangle gable fill
    for k in range(4):
        frac = k / 4.0
        gw = (w + 0.12) * (1.0 - frac)
        box_b(cx, y_front - 0.02, z0 + h + frac * roof_h, gw, 0.16, roof_h / 4.0 + 0.04, 'ivory')

def through_arch_bay(cx, y0, y1, z0, bay_w, arch_h, arch_r):
    """Real open through-archway through front range from y0 to y1."""
    d = y1 - y0
    cy = 0.5 * (y0 + y1)
    spring_z = z0 + arch_h - arch_r
    # Arch spandrels (left and right above spring line)
    segs = 10
    for i in range(segs):
        a0 = PI * i / segs
        a1 = PI * (i + 1) / segs
        am = 0.5 * (a0 + a1)
        seg_w = arch_r * (a1 - a0) * 1.12
        ax = cx + math.cos(am) * (arch_r + 0.12)
        az = spring_z + math.sin(am) * (arch_r + 0.12)
        deg = math.degrees(am - PI * 0.5)
        # Ivory arch voussoir ring front & back
        box(ax, y0 - 0.06, az, seg_w, 0.32, 0.34, 'ivory', 0, -deg, 0)
        box(ax, y1 + 0.06, az, seg_w, 0.32, 0.34, 'ivory', 0, -deg, 0)
        # Brick vault soffit inside the arch
        vx = cx + math.cos(am) * (arch_r + 0.18)
        vz = spring_z + math.sin(am) * (arch_r + 0.18)
        box(vx, cy, vz, seg_w, d, 0.30, 'brick', 0, -deg, 0)
    # Corner spandrel fill blocks so brick meets floor slab cleanly
    for sx in (-1, 1):
        for k in range(4):
            frac = (k + 0.5) / 4.0
            ang = frac * (PI * 0.5)
            ix = arch_r * math.cos(ang)
            iz = arch_r * math.sin(ang)
            fill_w = max(0.2, bay_w * 0.5 - ix)
            box_b(cx + sx * (ix + fill_w * 0.5), cy, spring_z + iz - 0.25, fill_w, d, (arch_r - iz) + 0.35, 'brick')
    # Cross-bracing iron tie rods just under the arch crown (visible in front elevation)
    box(cx, y0 + 0.45, spring_z + arch_r * 0.52, arch_r * 1.65, 0.08, 0.08, 'iron', 0, 14, 0)
    box(cx, y0 + 0.45, spring_z + arch_r * 0.52, arch_r * 1.65, 0.08, 0.08, 'iron', 0, -14, 0)

def clock_face(cx, cy, cz, r, normal_axis, sign):
    """Circular clock with dark iron dial, gold rim, 12 ticks, and two hands."""
    out = sign * 0.12
    if normal_axis == 'y':
        # Dial base (rotated disc via octagonal/16-gon ring of segments or thin box? drum is vertical!)
        # Build a clean vertical circular dial using rotated boxes around Y axis
        segs = 16
        for i in range(segs):
            deg = 360.0 * i / segs
            box(cx, cy + out * 0.6, cz, r * 2.0, 0.14, r * 0.42, 'iron', 0, deg, 0)
        for i in range(segs):
            a = TAU * i / segs
            rx = cx + math.cos(a) * r
            rz = cz + math.sin(a) * r
            box(rx, cy + out * 1.15, rz, r * 0.42, 0.12, 0.14, 'gold', 0, -math.degrees(a - PI * 0.5), 0)
        # Hour ticks
        for i in range(12):
            a = TAU * i / 12.0
            tx = cx + math.cos(a) * (r * 0.80)
            tz = cz + math.sin(a) * (r * 0.80)
            box(tx, cy + out * 1.3, tz, 0.12 if i % 3 == 0 else 0.07, 0.08, 0.24 if i % 3 == 0 else 0.16, 'gold', 0, -math.degrees(a - PI * 0.5), 0)
        # Hands (approx 10:10)
        box(cx, cy + out * 1.5, cz, 0.10, 0.08, 0.10, 'gold')
        box(cx + sign * 0.30, cy + out * 1.45, cz + 0.32, 0.08, 0.08, r * 0.68, 'gold', 0, -40, 0)
        box(cx - sign * 0.26, cy + out * 1.45, cz + 0.22, 0.10, 0.08, r * 0.48, 'gold', 0, 50, 0)
    else:
        segs = 16
        for i in range(segs):
            deg = 360.0 * i / segs
            box(cx + out * 0.6, cy, cz, 0.14, r * 2.0, r * 0.42, 'iron', deg, 0, 0)
        for i in range(segs):
            a = TAU * i / segs
            ry = cy + math.cos(a) * r
            rz = cz + math.sin(a) * r
            box(cx + out * 1.15, ry, rz, 0.12, r * 0.42, 0.14, 'gold', math.degrees(a - PI * 0.5), 0, 0)
        for i in range(12):
            a = TAU * i / 12.0
            ty = cy + math.cos(a) * (r * 0.80)
            tz = cz + math.sin(a) * (r * 0.80)
            box(cx + out * 1.3, ty, tz, 0.08, 0.12 if i % 3 == 0 else 0.07, 0.24 if i % 3 == 0 else 0.16, 'gold', math.degrees(a - PI * 0.5), 0, 0)
        box(cx + out * 1.5, cy, cz, 0.08, 0.10, 0.10, 'gold')
        box(cx + out * 1.45, cy + 0.30, cz + 0.32, 0.08, 0.08, r * 0.68, 'gold', 40, 0, 0)
        box(cx + out * 1.45, cy - 0.26, cz + 0.22, 0.08, 0.10, r * 0.48, 'gold', -50, 0, 0)


# =============================================================================
# 1. FRONT RANGE (x = -17..17, y = -12..-4)
# =============================================================================
# Upper stories (2nd and 3rd floor solid brick shell above the arcade)
# Arcade openings occupy x = -8.6 .. 8.2, z = 0 .. 5.4
F_X0, F_X1 = -17.0, 17.0
F_Y0, F_Y1 = -12.0, -4.0
F_D = F_Y1 - F_Y0
F_CY = 0.5 * (F_Y0 + F_Y1)
F_EAVE_Z = 14.0

# Solid ground flanks (left of arches and right of arches)
box_b(-12.8, F_CY, 0.0, 8.4, F_D, 0.65, 'stone')
box_b(-12.8, F_CY, 0.65, 8.4, F_D, 5.15, 'brick')
box_b(12.6, F_CY, 0.0, 8.8, F_D, 0.65, 'stone')
box_b(12.6, F_CY, 0.65, 8.8, F_D, 5.15, 'brick')

# Four arcade piers between x=-8.6 and x=8.2
arch_centers = [-5.8, -0.2, 5.4]
arch_r = 2.05
pier_xs = [-8.6, -3.0, 2.6, 8.2]
for px in pier_xs:
    box_b(px, F_CY, 0.0, 1.45, F_D, 0.65, 'stone')
    box_b(px, F_CY, 0.65, 1.45, F_D, 5.15, 'brick')
    # Ivory pier trim front and back
    box_b(px, F_Y0 - 0.06, 0.65, 0.62, 0.22, 3.0, 'ivory')
    box_b(px, F_Y1 + 0.06, 0.65, 0.62, 0.22, 3.0, 'ivory')

# Real through arches
for ac in arch_centers:
    through_arch_bay(ac, F_Y0, F_Y1, 0.0, 5.6, 5.4, arch_r)

# Upper front range brick body (floors 2 & 3)
box_b(0.0, F_CY, 5.4, 34.0, F_D, F_EAVE_Z - 5.4, 'brick')

# Horizontal ivory belt courses & cornice on front range
for bz in (5.65, 9.75, 13.75):
    box_b(0.0, F_Y0 - 0.12, bz, 34.3, 0.30, 0.26, 'ivory')
    box_b(0.0, F_Y1 + 0.12, bz, 34.3, 0.30, 0.26, 'ivory')
box_b(0.0, F_Y0 - 0.22, F_EAVE_Z - 0.08, 34.6, 0.48, 0.22, 'slate')
box_b(0.0, F_Y1 + 0.22, F_EAVE_Z - 0.08, 34.6, 0.48, 0.22, 'slate')

# Front range windows (floors 2 arched, floor 3 rectangular)
front_win_xs = [-6.8, -4.0, -1.2, 1.6, 4.4, 7.2]
for wx in front_win_xs:
    arched_window(wx, F_Y0, 6.25, 1.45, 2.85, 'y', -1)
    rect_window(wx, F_Y0, 10.35, 1.45, 2.55, 'y', -1)
    # Rear courtyard windows
    arched_window(wx, F_Y1, 6.25, 1.45, 2.85, 'y', 1)
    rect_window(wx, F_Y1, 10.35, 1.45, 2.55, 'y', 1)

# Side exposed window on west end of front range
arched_window(F_X0, F_CY, 6.25, 1.5, 2.85, 'x', -1)
rect_window(F_X0, F_CY, 10.35, 1.5, 2.55, 'x', -1)

# Two front balconies above the 1st and 3rd arches
balcony(-5.8, F_Y0 - 0.62, 5.90, 4.4, 1.25, 'y', -1)
balcony(5.4, F_Y0 - 0.62, 5.90, 4.4, 1.25, 'y', -1)

# Front range pitched slate roof
pitched_roof_x(F_X0, F_X1, F_Y0, F_Y1, F_EAVE_Z, 4.15, 'slate', 'copper')

# Three front dormers
for dx in (-5.8, -0.2, 5.4):
    dormer_front(dx, F_Y0 + 0.55, F_EAVE_Z + 0.35, 2.25, 2.05, 2.75)


# =============================================================================
# 2. CLOCK TOWER (front-left corner, total height = 33.84m)
# =============================================================================
T_CX, T_CY = -12.2, -12.0
T_W = 6.6
T_X0, T_X1 = T_CX - T_W * 0.5, T_CX + T_W * 0.5
T_Y0, T_Y1 = T_CY - T_W * 0.5, T_CY + T_W * 0.5

# Stone plinth
box_b(T_CX, T_CY, 0.0, T_W + 0.38, T_W + 0.38, 0.72, 'stone')
# Main brick tower shaft up to belfry deck
T_CLOCK_TOP = 21.8
box_b(T_CX, T_CY, 0.72, T_W, T_W, T_CLOCK_TOP - 0.72, 'brick')

# Ivory corner quoins up the shaft
for sx in (-1, 1):
    for sy in (-1, 1):
        quoins_corner(T_CX + sx * (T_W * 0.5), T_CY + sy * (T_W * 0.5), 0.72, T_CLOCK_TOP - 0.3, 0.56, 0.48)

# Belt courses around tower
for bz in (4.5, 8.6, 12.7, 16.8, 21.5):
    box_b(T_CX, T_CY, bz, T_W + 0.38, T_W + 0.38, 0.28, 'ivory')

# 4 levels of twin arched windows on front (-Y) and west (-X) faces, plus upper levels on +X/+Y
for fz in (1.15, 5.25, 9.35, 13.45):
    for off in (-1.25, 1.25):
        arched_window(T_CX + off, T_Y0, fz, 1.38, 2.75, 'y', -1)
        arched_window(T_X0, T_CY + off, fz, 1.38, 2.75, 'x', -1)
    if fz >= 13.0:
        for off in (-1.25, 1.25):
            arched_window(T_CX + off, T_Y1, fz, 1.38, 2.75, 'y', 1)
            arched_window(T_X1, T_CY + off, fz, 1.38, 2.75, 'x', 1)

# Clock faces (4 sides)
CLOCK_Z = 19.35
clock_face(T_CX, T_Y0, CLOCK_Z, 1.72, 'y', -1)
clock_face(T_CX, T_Y1, CLOCK_Z, 1.72, 'y', 1)
clock_face(T_X0, T_CY, CLOCK_Z, 1.72, 'x', -1)
clock_face(T_X1, T_CY, CLOCK_Z, 1.72, 'x', 1)

# Belfry open stage (Z = 21.8 .. 24.85)
BELFRY_Z0 = 21.8
BELFRY_Z1 = 24.85
box_b(T_CX, T_CY, BELFRY_Z0 - 0.10, T_W + 0.72, T_W + 0.72, 0.36, 'slate')
# Railings around belfry deck
r_off = T_W * 0.5 + 0.22
railing_y(T_CX - r_off, T_CX + r_off, T_CY - r_off, BELFRY_Z0 + 0.26, 0.92, 0.28)
railing_y(T_CX - r_off, T_CX + r_off, T_CY + r_off, BELFRY_Z0 + 0.26, 0.92, 0.28)
railing_x(T_CY - r_off, T_CY + r_off, T_CX - r_off, BELFRY_Z0 + 0.26, 0.92, 0.28)
railing_x(T_CY - r_off, T_CY + r_off, T_CX + r_off, BELFRY_Z0 + 0.26, 0.92, 0.28)

# Four ivory corner piers supporting belfry roof
p_off = T_W * 0.5 - 0.45
for sx in (-1, 1):
    for sy in (-1, 1):
        box_b(T_CX + sx * p_off, T_CY + sy * p_off, BELFRY_Z0 + 0.24, 0.85, 0.85, BELFRY_Z1 - BELFRY_Z0 - 0.24, 'ivory')

# Hanging gold bell inside open belfry
box_b(T_CX, T_CY, BELFRY_Z1 - 0.35, 3.8, 0.22, 0.22, 'iron')
drum_b(T_CX, T_CY, BELFRY_Z0 + 0.75, 1.05, 0.55, 1.25, 16, 'gold')
drum_b(T_CX, T_CY, BELFRY_Z0 + 2.0, 0.55, 0.28, 0.40, 16, 'gold')
drum_b(T_CX, T_CY, BELFRY_Z0 + 0.55, 0.16, 0.12, 0.30, 8, 'iron')

# Belfry flared square copper roof
drum_b(T_CX, T_CY, BELFRY_Z1, 4.95, 2.75, 1.65, 4, 'copper', 45)
box_b(T_CX, T_CY, BELFRY_Z1 - 0.12, 7.15, 7.15, 0.22, 'slate')

# Octagonal ivory drum lantern
drum_b(T_CX, T_CY, 26.5, 2.25, 2.25, 1.35, 8, 'ivory', 22.5)
drum_b(T_CX, T_CY, 27.85, 2.40, 2.35, 0.24, 8, 'slate', 22.5)

# Octagonal copper spire
drum_b(T_CX, T_CY, 28.09, 2.32, 0.18, 4.10, 8, 'copper', 22.5)

# Gold finial and flagpole reaching exact overall height 33.84m
drum_b(T_CX, T_CY, 32.15, 0.32, 0.32, 0.35, 12, 'gold')
# Pole from 32.30 to 33.84 -> height = 1.54
box_b(T_CX, T_CY, 32.30, 0.10, 0.10, 1.54, 'iron')
# Red flag pointing toward +X near top
box_b(T_CX + 0.88, T_CY, 33.05, 1.65, 0.08, 0.68, 'red')


# =============================================================================
# 3. CORNER ROTUNDA (front-right corner)
# =============================================================================
R_CX, R_CY = 12.6, -11.4
R_RAD = 4.35
R_TOP = 14.0

# Stone plinth base
drum_b(R_CX, R_CY, 0.0, R_RAD + 0.25, R_RAD + 0.25, 0.72, 24, 'stone')
# Main brick cylinder
drum_b(R_CX, R_CY, 0.72, R_RAD, R_RAD, R_TOP - 0.72, 24, 'brick')
# Belt courses
for bz in (4.9, 9.4, 13.7):
    drum_b(R_CX, R_CY, bz, R_RAD + 0.16, R_RAD + 0.16, 0.28, 24, 'ivory')
# Slate eave ring
drum_b(R_CX, R_CY, R_TOP, R_RAD + 0.35, R_RAD + 0.35, 0.28, 24, 'slate')

# Radial arched windows around exposed curve of rotunda
for fz in (1.25, 5.55, 10.05):
    for deg in range(-150, 31, 30):
        a = math.radians(deg)
        wx = R_CX + math.cos(a) * (R_RAD + 0.04)
        wy = R_CY + math.sin(a) * (R_RAD + 0.04)
        # Orient radial window outward
        box(wx, wy, fz + 1.35, 0.24, 1.28, 2.75, 'ivory', 0, 0, deg)
        box(wx + math.cos(a) * 0.06, wy + math.sin(a) * 0.06, fz + 1.35, 0.14, 0.96, 2.35, 'glass', 0, 0, deg)
        box(wx + math.cos(a) * 0.11, wy + math.sin(a) * 0.11, fz + 1.35, 0.08, 0.06, 2.35, 'iron', 0, 0, deg)
        box(wx + math.cos(a) * 0.11, wy + math.sin(a) * 0.11, fz + 1.45, 0.08, 0.96, 0.06, 'iron', 0, 0, deg)

# Smooth stepped copper dome
dome_steps = 9
dome_h = 4.25
for i in range(dome_steps):
    t0 = i / dome_steps
    t1 = (i + 1) / dome_steps
    r0 = R_RAD * math.cos(t0 * PI * 0.48)
    r1 = R_RAD * math.cos(t1 * PI * 0.48)
    z0 = R_TOP + 0.26 + dome_h * math.sin(t0 * PI * 0.5)
    z1 = R_TOP + 0.26 + dome_h * math.sin(t1 * PI * 0.5)
    drum_b(R_CX, R_CY, z0, max(0.3, r0), max(0.25, r1), max(0.15, z1 - z0 + 0.02), 24, 'copper')

# Dome lantern & finial
L_Z = R_TOP + 0.26 + dome_h
drum_b(R_CX, R_CY, L_Z - 0.1, 1.15, 1.15, 0.22, 12, 'gold')
drum_b(R_CX, R_CY, L_Z + 0.12, 0.95, 0.95, 1.05, 8, 'slate', 22.5)
drum_b(R_CX, R_CY, L_Z + 1.17, 1.12, 0.12, 1.15, 8, 'slate', 22.5)
drum_b(R_CX, R_CY, L_Z + 2.30, 0.22, 0.22, 0.30, 8, 'gold')


# =============================================================================
# 4. WEST WING (longer left wing, x = -17..-8.8, y = -4..16.2)
# =============================================================================
WW_X0, WW_X1 = -17.0, -8.8
WW_Y0, WW_Y1 = -4.0, 16.2
WW_W = WW_X1 - WW_X0
WW_D = WW_Y1 - WW_Y0
WW_CX = 0.5 * (WW_X0 + WW_X1)
WW_CY = 0.5 * (WW_Y0 + WW_Y1)
WW_EAVE = 13.8

box_b(WW_CX, WW_CY, 0.0, WW_W + 0.2, WW_D + 0.1, 0.72, 'stone')
box_b(WW_CX, WW_CY, 0.72, WW_W, WW_D, WW_EAVE - 0.72, 'brick')

# Quoins on north corners of west wing
quoins_corner(WW_X0, WW_Y1, 0.72, WW_EAVE - 0.2, 0.50, 0.45)
quoins_corner(WW_X1, WW_Y1, 0.72, WW_EAVE - 0.2, 0.50, 0.45)

# Belt courses
for bz in (4.9, 9.3, 13.5):
    box_b(WW_CX, WW_CY, bz, WW_W + 0.22, WW_D + 0.22, 0.26, 'ivory')

# Windows along west (-X) outer wall and east (+X) courtyard wall
for wy in (-1.2, 2.2, 5.6, 9.0, 12.4):
    arched_window(WW_X0, wy, 1.35, 1.45, 2.75, 'x', -1)
    rect_window(WW_X0, wy, 5.65, 1.45, 2.55, 'x', -1)
    rect_window(WW_X0, wy, 10.05, 1.45, 2.45, 'x', -1)
    arched_window(WW_X1, wy, 1.35, 1.45, 2.75, 'x', 1)
    rect_window(WW_X1, wy, 5.65, 1.45, 2.55, 'x', 1)
    rect_window(WW_X1, wy, 10.05, 1.45, 2.45, 'x', 1)

# North gable wall windows
for wx in (-14.8, -12.9, -11.0):
    arched_window(wx, WW_Y1, 1.35, 1.32, 2.65, 'y', 1)
    rect_window(wx, WW_Y1, 5.65, 1.32, 2.45, 'y', 1)
    rect_window(wx, WW_Y1, 10.05, 1.32, 2.35, 'y', 1)

# West wing pitched slate roof + gable fill
pitched_roof_y(WW_X0, WW_X1, WW_Y0, WW_Y1, WW_EAVE, 3.85, 'slate', 'copper')
for k in range(6):
    frac = k / 6.0
    gw = WW_W * (1.0 - frac)
    box_b(WW_CX, WW_Y1 - 0.35, WW_EAVE + frac * 3.85, gw, 0.70, 3.85 / 6.0 + 0.05, 'brick')

# Two chimneys on west wing roof
chimney(-11.2, 0.5, WW_EAVE + 1.8, 3.1)
chimney(-11.2, 12.2, WW_EAVE + 1.8, 3.1)

# Two courtyard balconies on east face of west wing flanking the bridge
balcony(WW_X1 + 0.62, 0.2, 5.25, 1.25, 4.4, 'x', 1)
balcony(WW_X1 + 0.62, 11.4, 5.25, 1.25, 4.4, 'x', 1)


# =============================================================================
# 5. EAST WING (shorter right wing, x = 9.0..17.0, y = -4..10.2)
# =============================================================================
EW_X0, EW_X1 = 9.0, 17.0
EW_Y0, EW_Y1 = -4.0, 10.2
EW_W = EW_X1 - EW_X0
EW_D = EW_Y1 - EW_Y0
EW_CX = 0.5 * (EW_X0 + EW_X1)
EW_CY = 0.5 * (EW_Y0 + EW_Y1)
EW_EAVE = 10.0

box_b(EW_CX, EW_CY, 0.0, EW_W + 0.2, EW_D + 0.1, 0.72, 'stone')
box_b(EW_CX, EW_CY, 0.72, EW_W, EW_D, EW_EAVE - 0.72, 'brick')

quoins_corner(EW_X0, EW_Y1, 0.72, EW_EAVE - 0.2, 0.50, 0.45)
quoins_corner(EW_X1, EW_Y1, 0.72, EW_EAVE - 0.2, 0.50, 0.45)

for bz in (4.9, 9.7):
    box_b(EW_CX, EW_CY, bz, EW_W + 0.22, EW_D + 0.22, 0.26, 'ivory')

for wy in (-1.0, 2.2, 5.4, 8.2):
    arched_window(EW_X1, wy, 1.35, 1.45, 2.75, 'x', 1)
    rect_window(EW_X1, wy, 5.65, 1.45, 2.55, 'x', 1)
    arched_window(EW_X0, wy, 1.35, 1.45, 2.75, 'x', -1)
    rect_window(EW_X0, wy, 5.65, 1.45, 2.55, 'x', -1)

for wx in (11.2, 14.2):
    arched_window(wx, EW_Y1, 1.35, 1.38, 2.75, 'y', 1)
    rect_window(wx, EW_Y1, 5.65, 1.38, 2.55, 'y', 1)

pitched_roof_y(EW_X0, EW_X1, EW_Y0, EW_Y1, EW_EAVE, 3.65, 'slate', 'copper')
for k in range(6):
    frac = k / 6.0
    gw = EW_W * (1.0 - frac)
    box_b(EW_CX, EW_Y1 - 0.35, EW_EAVE + frac * 3.65, gw, 0.70, 3.65 / 6.0 + 0.05, 'brick')

# Two chimneys on east wing roof
chimney(14.5, 0.2, EW_EAVE + 1.6, 2.9)
chimney(14.5, 7.6, EW_EAVE + 1.6, 2.9)


# =============================================================================
# 6. GLASS BRIDGE (spanning courtyard between West & East wings)
# =============================================================================
BR_X0, BR_X1 = WW_X1, EW_X0
BR_LEN = BR_X1 - BR_X0
BR_CX = 0.5 * (BR_X0 + BR_X1)
BR_CY = 5.6
BR_W = 3.2
BR_Z0 = 5.25
BR_WALL_H = 2.65
BR_ARCH_R = BR_W * 0.5

# Floor deck
box_b(BR_CX, BR_CY, BR_Z0 - 0.18, BR_LEN, BR_W, 0.22, 'iron')
box_b(BR_CX, BR_CY, BR_Z0 + 0.04, BR_LEN, BR_W - 0.2, 0.06, 'wood')

# Underside steel truss bracing
n_truss = 10
truss_h = 0.85
for sgn in (-1, 1):
    ty = BR_CY + sgn * (BR_W * 0.5 - 0.12)
    box_b(BR_CX, ty, BR_Z0 - truss_h - 0.12, BR_LEN, 0.10, 0.10, 'iron')
    for i in range(n_truss):
        x_a = BR_X0 + BR_LEN * i / n_truss
        x_b = BR_X0 + BR_LEN * (i + 1) / n_truss
        xm = 0.5 * (x_a + x_b)
        seg = BR_LEN / n_truss
        box_b(x_a, ty, BR_Z0 - truss_h - 0.12, 0.09, 0.09, truss_h, 'iron')
        ang = math.degrees(math.atan2(truss_h, seg))
        diag = math.sqrt(seg * seg + truss_h * truss_h)
        box(xm, ty, BR_Z0 - 0.12 - truss_h * 0.5, diag, 0.07, 0.07, 'iron', 0, ang if i % 2 == 0 else -ang, 0)

# Glazed side walls
for sgn in (-1, 1):
    sy = BR_CY + sgn * (BR_W * 0.5 - 0.05)
    box_b(BR_CX, sy, BR_Z0 + 0.08, BR_LEN, 0.08, BR_WALL_H, 'glass')
    box_b(BR_CX, sy, BR_Z0 + 0.08, BR_LEN, 0.12, 0.10, 'iron')
    box_b(BR_CX, sy, BR_Z0 + BR_WALL_H, BR_LEN, 0.12, 0.12, 'iron')
    box_b(BR_CX, sy, BR_Z0 + BR_WALL_H * 0.52, BR_LEN, 0.10, 0.07, 'iron')

# Barrel-vault glass roof with closely spaced ribs
n_ribs = 14
arc_segs = 10
for i in range(arc_segs):
    a0 = PI * i / arc_segs
    a1 = PI * (i + 1) / arc_segs
    am = 0.5 * (a0 + a1)
    seg_w = BR_ARCH_R * (a1 - a0) * 1.08
    ry = BR_CY + math.cos(am) * BR_ARCH_R
    rz = BR_Z0 + BR_WALL_H + math.sin(am) * BR_ARCH_R
    deg = math.degrees(am - PI * 0.5)
    box(BR_CX, ry, rz, BR_LEN, seg_w, 0.08, 'glass', deg, 0, 0)

for j in range(n_ribs + 1):
    rx = BR_X0 + BR_LEN * j / n_ribs
    for sgn in (-1, 1):
        box_b(rx, BR_CY + sgn * (BR_W * 0.5 - 0.04), BR_Z0, 0.10, 0.10, BR_WALL_H, 'iron')
    for i in range(arc_segs):
        a0 = PI * i / arc_segs
        a1 = PI * (i + 1) / arc_segs
        am = 0.5 * (a0 + a1)
        seg_w = BR_ARCH_R * (a1 - a0) * 1.12
        ry = BR_CY + math.cos(am) * (BR_ARCH_R + 0.03)
        rz = BR_Z0 + BR_WALL_H + math.sin(am) * (BR_ARCH_R + 0.03)
        deg = math.degrees(am - PI * 0.5)
        box(rx, ry, rz, 0.10, seg_w, 0.12, 'copper' if j % 2 == 0 else 'iron', deg, 0, 0)


# =============================================================================
# 7. SPIRAL STAIR (courtyard, north-west corner of East Wing)
# =============================================================================
S_CX, S_CY = 6.9, 10.6
S_R = 1.95
S_H = 5.35
S_STEPS = 24

# Central iron column
drum_b(S_CX, S_CY, 0.0, 0.22, 0.22, S_H + 1.0, 12, 'iron')

# Helical wooden treads with iron balusters and curved wooden handrail
for i in range(S_STEPS):
    t = i / S_STEPS
    ang_deg = 360.0 * 1.35 * t - 40.0
    ang = math.radians(ang_deg)
    tz = S_H * t
    tx = S_CX + math.cos(ang) * (S_R * 0.54)
    ty = S_CY + math.sin(ang) * (S_R * 0.54)
    box_b(tx, ty, tz, S_R * 0.92, 0.52, 0.10, 'wood', 0, 0, ang_deg)
    # Outer iron baluster
    bx = S_CX + math.cos(ang) * (S_R * 0.94)
    by = S_CY + math.sin(ang) * (S_R * 0.94)
    box_b(bx, by, tz + 0.08, 0.06, 0.06, 0.95, 'iron')
    # Handrail segment
    box(bx, by, tz + 1.04, 0.09, 0.58, 0.09, 'wood', 18, 0, ang_deg)

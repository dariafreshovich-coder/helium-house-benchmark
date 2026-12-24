# Meridian Court 3D Reconstruction (court06)
# Ground Z=0, Front faces -Y, Top view +Y up
# Front range main walls x=-17..17, y=-12..-4
# Overall height including flagpole: 33.84m

def make_arch(cx, cy, z0, z_spring, span, depth, height, m_wall, m_trim, segs=12, axis='y'):
    """Build a solid wall spandrel with a true through-arch opening."""
    r = span * 0.5
    thick = depth
    for i in range(segs):
        a0 = math.pi * i / segs
        a1 = math.pi * (i + 1) / segs
        am = 0.5 * (a0 + a1)
        u0 = r * math.cos(a0)
        u1 = r * math.cos(a1)
        v0 = r * math.sin(a0)
        v1 = r * math.sin(a1)
        um = 0.5 * (u0 + u1)
        vm = 0.5 * (v0 + v1)
        du = abs(u1 - u0)
        top_z = z0 + height
        bot_z = z_spring + vm
        if top_z > bot_z + 0.02 and du > 0.01:
            cz = 0.5 * (bot_z + top_z)
            ch = top_z - bot_z
            if axis == 'y':
                box(cx + um, cy, cz, du + 0.04, thick, ch, m_wall)
            else:
                box(cx, cy + um, cz, thick, du + 0.04, ch, m_wall)
        # Arch ring voussoir trim on both faces
        deg = math.degrees(am) - 90.0
        seg_len = math.hypot(u1 - u0, v1 - v0) + 0.06
        if axis == 'y':
            for side in (-1, 1):
                box(cx + um, cy + side * (thick * 0.5 + 0.04), z_spring + vm,
                    seg_len, 0.14, 0.24, m_trim, ry=-deg)
        else:
            for side in (-1, 1):
                box(cx + side * (thick * 0.5 + 0.04), cy + um, z_spring + vm,
                    0.14, seg_len, 0.24, m_trim, rx=deg)


def make_window(cx, cy, cz, w, h, normal, arched=False, frame_m='ivory', glass_m='glass'):
    """Place a recessed-look window with ivory trim, sill, mullions, and optional arch head."""
    # normal: '-y', '+y', '-x', '+x'
    t_glass = 0.06
    t_frame = 0.14
    fw = 0.12
    if normal in ('-y', '+y'):
        s = -1 if normal == '-y' else 1
        # glass pane
        box(cx, cy + s * 0.03, cz, w - 0.12, t_glass, h - 0.12, glass_m)
        # outer frame
        box(cx - w * 0.5 + fw * 0.5, cy + s * 0.07, cz, fw, t_frame, h, frame_m)
        box(cx + w * 0.5 - fw * 0.5, cy + s * 0.07, cz, fw, t_frame, h, frame_m)
        box(cx, cy + s * 0.07, cz - h * 0.5 + fw * 0.5, w + 0.18, t_frame + 0.08, fw + 0.04, frame_m)
        box(cx, cy + s * 0.07, cz + h * 0.5 - fw * 0.5, w + 0.10, t_frame + 0.04, fw, frame_m)
        # mullions
        box(cx, cy + s * 0.06, cz, 0.06, 0.10, h - 0.16, frame_m)
        box(cx, cy + s * 0.06, cz + h * 0.08, w - 0.16, 0.10, 0.06, frame_m)
        if arched:
            r = w * 0.48
            for i in range(6):
                a = math.pi * (i + 0.5) / 6.0
                ax = cx + r * math.cos(a)
                az = cz + h * 0.5 - 0.06 + r * 0.45 * math.sin(a)
                deg = math.degrees(a) - 90.0
                box(ax, cy + s * 0.08, az, r * 0.6, 0.16, 0.16, frame_m, ry=-deg)
            box(cx, cy + s * 0.09, cz + h * 0.5 + r * 0.45, 0.24, 0.18, 0.28, frame_m)
    else:
        s = -1 if normal == '-x' else 1
        box(cx + s * 0.03, cy, cz, t_glass, w - 0.12, h - 0.12, glass_m)
        box(cx + s * 0.07, cy - w * 0.5 + fw * 0.5, cz, t_frame, fw, h, frame_m)
        box(cx + s * 0.07, cy + w * 0.5 - fw * 0.5, cz, t_frame, fw, h, frame_m)
        box(cx + s * 0.07, cy, cz - h * 0.5 + fw * 0.5, t_frame + 0.08, w + 0.18, fw + 0.04, frame_m)
        box(cx + s * 0.07, cy, cz + h * 0.5 - fw * 0.5, t_frame + 0.04, w + 0.10, fw, frame_m)
        box(cx + s * 0.06, cy, cz, 0.10, 0.06, h - 0.16, frame_m)
        box(cx + s * 0.06, cy, cz + h * 0.08, 0.10, w - 0.16, 0.06, frame_m)
        if arched:
            r = w * 0.48
            for i in range(6):
                a = math.pi * (i + 0.5) / 6.0
                ay = cy + r * math.cos(a)
                az = cz + h * 0.5 - 0.06 + r * 0.45 * math.sin(a)
                deg = math.degrees(a) - 90.0
                box(cx + s * 0.08, ay, az, 0.16, r * 0.6, 0.16, frame_m, rx=deg)
            box(cx + s * 0.09, cy, cz + h * 0.5 + r * 0.45, 0.18, 0.24, 0.28, frame_m)


def make_quoins(x, y, z0, z1, step=0.55, w1=0.55, w2=0.35):
    """Alternating ivory corner quoins."""
    n = int((z1 - z0) / step)
    for i in range(n):
        cz = z0 + (i + 0.5) * step
        sx = w1 if i % 2 == 0 else w2
        sy = w2 if i % 2 == 0 else w1
        box(x, y, cz, sx, sy, step * 0.88, 'ivory')


def make_pitched_roof(cx, cy, z_eave, length, span, rise, axis='x', m_roof='slate', m_ridge='copper', seams=12):
    """Pitched gable roof with copper ridge and standing seams."""
    half = span * 0.5
    slope_len = math.hypot(half, rise)
    ang = math.degrees(math.atan2(rise, half))
    if axis == 'x':
        # ridge runs along X, slopes face -Y and +Y
        box(cx, cy - half * 0.5, z_eave + rise * 0.5, length, slope_len, 0.26, m_roof, rx=ang)
        box(cx, cy + half * 0.5, z_eave + rise * 0.5, length, slope_len, 0.26, m_roof, rx=-ang)
        box(cx, cy, z_eave + rise + 0.08, length + 0.1, 0.34, 0.26, m_ridge)
        # standing seams
        for i in range(seams + 1):
            sx = cx - length * 0.5 + length * i / seams
            box(sx, cy - half * 0.5, z_eave + rise * 0.5 + 0.14, 0.07, slope_len + 0.05, 0.10, m_ridge, rx=ang)
            box(sx, cy + half * 0.5, z_eave + rise * 0.5 + 0.14, 0.07, slope_len + 0.05, 0.10, m_ridge, rx=-ang)
        # gable triangles
        steps = 8
        for side in (-1, 1):
            gx = cx + side * (length * 0.5 - 0.18)
            for k in range(steps):
                t = (k + 0.5) / steps
                gw = span * (1.0 - t)
                gz = z_eave + rise * t
                box(gx, cy, gz, 0.36, max(gw, 0.2), rise / steps + 0.05, 'brick')
    else:
        # ridge runs along Y, slopes face -X and +X
        box(cx - half * 0.5, cy, z_eave + rise * 0.5, slope_len, length, 0.26, m_roof, ry=-ang)
        box(cx + half * 0.5, cy, z_eave + rise * 0.5, slope_len, length, 0.26, m_roof, ry=ang)
        box(cx, cy, z_eave + rise + 0.08, 0.34, length + 0.1, 0.26, m_ridge)
        for i in range(seams + 1):
            sy = cy - length * 0.5 + length * i / seams
            box(cx - half * 0.5, sy, z_eave + rise * 0.5 + 0.14, slope_len + 0.05, 0.07, 0.10, m_ridge, ry=-ang)
            box(cx + half * 0.5, sy, z_eave + rise * 0.5 + 0.14, slope_len + 0.05, 0.07, 0.10, m_ridge, ry=ang)
        steps = 8
        for side in (-1, 1):
            gy = cy + side * (length * 0.5 - 0.18)
            for k in range(steps):
                t = (k + 0.5) / steps
                gw = span * (1.0 - t)
                gz = z_eave + rise * t
                box(cx, gy, gz, max(gw, 0.2), 0.36, rise / steps + 0.05, 'brick')


def make_chimney(cx, cy, z0, h=3.2):
    """Brick chimney with ivory cap."""
    box(cx, cy, z0 + h * 0.5, 1.35, 1.35, h, 'brick')
    box(cx, cy, z0 + h + 0.15, 1.65, 1.65, 0.30, 'ivory')
    box(cx, cy, z0 + h + 0.42, 0.45, 0.45, 0.45, 'stone')


def make_balcony(cx, cy, z, w, d=1.15):
    """Ivory slab balcony with iron railing."""
    box(cx, cy, z, w, d, 0.22, 'ivory')
    # brackets
    for bx in (cx - w * 0.38, cx, cx + w * 0.38):
        box(bx, cy + d * 0.22, z - 0.28, 0.22, d * 0.5, 0.38, 'stone')
    # iron railings
    y_front = cy - d * 0.5 + 0.06
    box(cx, y_front, z + 1.05, w, 0.07, 0.07, 'iron')
    box(cx, y_front, z + 0.25, w, 0.06, 0.06, 'iron')
    np = max(4, int(w / 0.32))
    for i in range(np + 1):
        px = cx - w * 0.5 + 0.06 + (w - 0.12) * i / np
        box(px, y_front, z + 0.62, 0.05, 0.05, 0.88, 'iron')
    for side in (-1, 1):
        sx = cx + side * (w * 0.5 - 0.04)
        box(sx, cy, z + 1.05, 0.07, d, 0.07, 'iron')
        box(sx, cy, z + 0.62, 0.05, d, 0.05, 'iron')


def make_dormer(cx, cy, z0):
    """Front range dormer with copper pitched roof and ivory pediment."""
    box(cx, cy, z0 + 1.05, 2.2, 2.4, 2.1, 'brick')
    make_window(cx, cy - 1.22, z0 + 1.0, 1.35, 1.35, '-y', arched=False)
    # pitched copper roof
    box(cx - 0.65, cy - 0.08, z0 + 2.42, 1.55, 2.75, 0.16, 'copper', ry=-30)
    box(cx + 0.65, cy - 0.08, z0 + 2.42, 1.55, 2.75, 0.16, 'copper', ry=30)
    box(cx, cy - 0.08, z0 + 2.82, 0.20, 2.8, 0.16, 'copper')
    # ivory front gable trim
    box(cx - 0.62, cy - 1.34, z0 + 2.38, 1.48, 0.18, 0.18, 'ivory', ry=-30)
    box(cx + 0.62, cy - 1.34, z0 + 2.38, 1.48, 0.18, 0.18, 'ivory', ry=30)


def make_clock_face(cx, cy, cz, radius, normal):
    """Clock face with dark slate dial, gold bezel, 12 ticks, and hands."""
    if normal == '-y':
        s = -1
        for i in range(24):
            a = 2.0 * math.pi * i / 24.0
            rx = cx + radius * math.cos(a)
            rz = cz + radius * math.sin(a)
            box(rx, cy + s * 0.08, rz, 0.24, 0.14, 0.52, 'gold', ry=-math.degrees(a))
        for k in range(12):
            a = 2.0 * math.pi * k / 12.0
            tx = cx + (radius - 0.26) * math.cos(a)
            tz = cz + (radius - 0.26) * math.sin(a)
            box(tx, cy + s * 0.12, tz, 0.09, 0.10, 0.28, 'gold', ry=90 - math.degrees(a))
        # dial disc via box mosaic octagon approximation
        box(cx, cy + s * 0.04, cz, radius * 1.85, 0.08, radius * 1.85, 'slate')
        box(cx, cy + s * 0.04, cz, radius * 1.85, 0.08, radius * 1.85, 'slate', ry=45)
        # hands
        box(cx + 0.35, cy + s * 0.16, cz + 0.28, 0.95, 0.06, 0.10, 'gold', ry=-38)
        box(cx - 0.22, cy + s * 0.16, cz + 0.42, 0.10, 0.06, 1.25, 'gold', ry=22)
        box(cx, cy + s * 0.18, cz, 0.22, 0.12, 0.22, 'gold')
    elif normal == '+y':
        s = 1
        for i in range(24):
            a = 2.0 * math.pi * i / 24.0
            rx = cx + radius * math.cos(a)
            rz = cz + radius * math.sin(a)
            box(rx, cy + s * 0.08, rz, 0.24, 0.14, 0.52, 'gold', ry=-math.degrees(a))
        box(cx, cy + s * 0.04, cz, radius * 1.85, 0.08, radius * 1.85, 'slate')
        box(cx, cy + s * 0.04, cz, radius * 1.85, 0.08, radius * 1.85, 'slate', ry=45)
        box(cx + 0.32, cy + s * 0.16, cz + 0.24, 0.9, 0.06, 0.10, 'gold', ry=-38)
        box(cx, cy + s * 0.16, cz + 0.45, 0.10, 0.06, 1.2, 'gold')
        box(cx, cy + s * 0.18, cz, 0.22, 0.12, 0.22, 'gold')
    else:
        s = -1 if normal == '-x' else 1
        for i in range(24):
            a = 2.0 * math.pi * i / 24.0
            ry = cy + radius * math.cos(a)
            rz = cz + radius * math.sin(a)
            box(cx + s * 0.08, ry, rz, 0.14, 0.24, 0.52, 'gold', rx=math.degrees(a))
        for k in range(12):
            a = 2.0 * math.pi * k / 12.0
            ty = cy + (radius - 0.26) * math.cos(a)
            tz = cz + (radius - 0.26) * math.sin(a)
            box(cx + s * 0.12, ty, tz, 0.10, 0.09, 0.28, 'gold', rx=math.degrees(a) - 90)
        box(cx + s * 0.04, cy, cz, 0.08, radius * 1.85, radius * 1.85, 'slate')
        box(cx + s * 0.04, cy, cz, 0.08, radius * 1.85, radius * 1.85, 'slate', rx=45)
        box(cx + s * 0.16, cy + 0.30, cz + 0.25, 0.06, 0.95, 0.10, 'gold', rx=38)
        box(cx + s * 0.16, cy - 0.18, cz + 0.42, 0.06, 0.10, 1.25, 'gold', rx=-20)
        box(cx + s * 0.18, cy, cz, 0.12, 0.22, 0.22, 'gold')


# ============================================================
# 1. FRONT RANGE  (x = -17..17, y = -12..-4)
# ============================================================
# Ground floor piers & 3 REAL THROUGH ARCHES spanning x = -9.0..8.6
arch_centers = [-5.8, -0.3, 5.2]
arch_span = 4.2
pier_xs = [-8.55, -3.05, 2.45, 7.95]
for px in pier_xs:
    box(px, -8.0, 0.35, 1.35, 8.2, 0.7, 'stone')
    box(px, -8.0, 2.95, 1.25, 8.0, 4.5, 'brick')
    # ivory impost blocks
    box(px, -12.05, 2.85, 1.45, 0.24, 0.28, 'ivory')
    box(px, -3.95, 2.85, 1.45, 0.24, 0.28, 'ivory')
    # ivory corner strips on front face
    make_quoins(px - 0.56, -12.06, 0.7, 2.75, step=0.5, w1=0.22, w2=0.14)
    make_quoins(px + 0.56, -12.06, 0.7, 2.75, step=0.5, w1=0.22, w2=0.14)

for acx in arch_centers:
    make_arch(acx, -8.0, 0.0, 2.8, arch_span, 8.0, 5.2, 'brick', 'ivory', segs=12, axis='y')

# Left flanking front-range stub (x = -17..-15)
box(-16.0, -8.0, 0.35, 2.0, 8.2, 0.7, 'stone')
box(-16.0, -8.0, 6.95, 2.0, 8.0, 12.5, 'brick')

# Solid upper floors of Front Range (z = 5.2..13.2) spanning x = -17..17
box(0.0, -8.0, 9.2, 34.0, 8.0, 8.0, 'brick')

# String courses & eaves cornice on Front Range
for zc, h, d, m in ((5.35, 0.35, 8.45, 'ivory'), (9.50, 0.32, 8.38, 'ivory'),
                    (13.38, 0.44, 8.65, 'ivory'), (13.65, 0.22, 8.85, 'stone')):
    box(0.0, -8.0, zc, 34.4, d, h, m)

# Front & rear windows on Floors 2 and 3 (6 bays)
bay_xs = [-6.8, -4.1, -1.4, 1.3, 4.0, 6.7]
for bx in bay_xs:
    # Front (-Y)
    make_window(bx, -12.0, 7.45, 1.45, 2.35, '-y', arched=True)
    make_window(bx, -12.0, 11.45, 1.45, 2.15, '-y', arched=False)
    # Rear courtyard (+Y)
    make_window(bx, -4.0, 7.45, 1.45, 2.35, '+y', arched=True)
    make_window(bx, -4.0, 11.45, 1.45, 2.15, '+y', arched=False)

# Front balconies (two flanking the central arch bay)
make_balcony(-5.45, -12.65, 5.42, 4.4, 1.15)
make_balcony(5.35, -12.65, 5.42, 4.4, 1.15)

# Front range pitched slate roof (z_eave = 13.7, rise = 4.0)
make_pitched_roof(0.0, -8.0, 13.7, 34.2, 8.5, 4.0, axis='x', m_roof='slate', m_ridge='copper', seams=20)

# 3 Front Dormers aligned over the 3 arches
for acx in arch_centers:
    make_dormer(acx, -10.55, 13.9)


# ============================================================
# 2. CLOCK TOWER  (front-left, center x=-12.0, y=-11.0)
# ============================================================
tx, ty = -12.0, -11.0
tw = 6.2
# Plinth
box(tx, ty, 0.4, tw + 0.45, tw + 0.45, 0.8, 'stone')
# Main brick shaft (z = 0.8..19.2)
box(tx, ty, 10.0, tw, tw, 18.4, 'brick')
# Corner quoins
for sx in (-1, 1):
    for sy in (-1, 1):
        make_quoins(tx + sx * (tw * 0.5), ty + sy * (tw * 0.5), 0.8, 19.1, step=0.58, w1=0.62, w2=0.40)

# String courses
for zc in (5.35, 9.50, 13.45, 19.18):
    box(tx, ty, zc, tw + 0.55, tw + 0.55, 0.36, 'ivory')
box(tx, ty, 19.48, tw + 1.05, tw + 1.05, 0.32, 'stone')

# Tower lower windows (3 floors, twin arched on front)
for zf in (2.85, 7.45, 11.45):
    for ox in (-1.25, 1.25):
        make_window(tx + ox, ty - tw * 0.5, zf, 1.35, 2.25, '-y', arched=True)
    for oy in (-1.25, 1.25):
        make_window(tx - tw * 0.5, ty + oy, zf, 1.35, 2.25, '-x', arched=True)

# Clock faces on all 4 sides (z = 16.35)
make_clock_face(tx, ty - tw * 0.5, 16.35, 1.65, '-y')
make_clock_face(tx, ty + tw * 0.5, 16.35, 1.65, '+y')
make_clock_face(tx - tw * 0.5, ty, 16.35, 1.65, '-x')
make_clock_face(tx + tw * 0.5, ty, 16.35, 1.65, '+x')

# Open Belfry (z = 19.65..22.65)
bz0, bz1 = 19.65, 22.65
# 4 corner piers
for sx in (-1, 1):
    for sy in (-1, 1):
        box(tx + sx * 2.45, ty + sy * 2.45, 0.5 * (bz0 + bz1), 0.72, 0.72, bz1 - bz0, 'ivory')
# Belfry arches top lintels
for side in (-1, 1):
    box(tx, ty + side * 2.45, bz1 - 0.25, 5.4, 0.65, 0.5, 'ivory')
    box(tx + side * 2.45, ty, bz1 - 0.25, 0.65, 5.4, 0.5, 'ivory')
# Iron belfry railings
r_b = 3.05
for side in (-1, 1):
    box(tx, ty + side * r_b, bz0 + 1.0, 2 * r_b, 0.08, 0.08, 'iron')
    box(tx + side * r_b, ty, bz0 + 1.0, 0.08, 2 * r_b, 0.08, 'iron')
    for k in range(11):
        p = -r_b + 2 * r_b * k / 10.0
        box(tx + p, ty + side * r_b, bz0 + 0.5, 0.06, 0.06, 1.0, 'iron')
        box(tx + side * r_b, ty + p, bz0 + 0.5, 0.06, 0.06, 1.0, 'iron')

# Hanging gold bell inside open belfry
box(tx, ty, bz1 - 0.6, 4.4, 0.28, 0.28, 'wood')
drum(tx, ty, 20.45, 1.05, 0.62, 1.15, 20, 'gold')
drum(tx, ty, 21.35, 0.62, 0.24, 0.65, 20, 'gold')
drum(tx, ty, 20.02, 0.22, 0.22, 0.3, 12, 'iron')

# Tower roof skirt (copper)
drum(tx, ty, 23.55, 4.55, 2.55, 1.85, 4, 'copper', phase=45)
# Ivory lantern neck (octagonal)
drum(tx, ty, 25.25, 2.15, 2.05, 1.65, 8, 'ivory', phase=22.5)
drum(tx, ty, 24.48, 2.35, 2.35, 0.22, 8, 'slate', phase=22.5)
drum(tx, ty, 26.05, 2.25, 2.25, 0.22, 8, 'slate', phase=22.5)
# Main copper spire (octagonal)
drum(tx, ty, 28.60, 2.15, 0.22, 4.95, 8, 'copper', phase=22.5)
# Finial & Flagpole reaching exact z = 33.84
drum(tx, ty, 31.22, 0.38, 0.18, 0.42, 12, 'gold')
drum(tx, ty, 31.62, 0.28, 0.28, 0.32, 12, 'gold')
drum(tx, ty, 32.81, 0.06, 0.04, 2.06, 10, 'iron')  # top = 33.84
# Red flag
box(tx + 0.72, ty, 33.22, 1.38, 0.06, 0.68, 'red')


# ============================================================
# 3. ROTUNDA  (front-right, center x=13.0, y=-11.5)
# ============================================================
rx, ry = 13.0, -11.5
rr = 4.35
# Stone plinth
drum(rx, ry, 0.38, rr + 0.22, rr + 0.22, 0.76, 24, 'stone')
# Brick cylinder body
drum(rx, ry, 7.0, rr, rr, 12.5, 24, 'brick')
# Ivory string courses & cornice
for zc, rad_add, h, m in ((5.35, 0.22, 0.34, 'ivory'), (9.50, 0.20, 0.32, 'ivory'),
                          (13.38, 0.34, 0.42, 'ivory'), (13.68, 0.48, 0.22, 'slate')):
    drum(rx, ry, zc, rr + rad_add, rr + rad_add, h, 24, m)

# Windows wrapping around the rotunda (12 bays around 360 deg, skipping buried inner back)
for i in range(12):
    ang_deg = -150 + i * 24
    ang = math.radians(ang_deg)
    wx = rx + (rr + 0.04) * math.cos(ang)
    wy = ry + (rr + 0.04) * math.sin(ang)
    # pilasters between windows
    p_ang = math.radians(ang_deg - 12)
    px = rx + (rr + 0.08) * math.cos(p_ang)
    py = ry + (rr + 0.08) * math.sin(p_ang)
    box(px, py, 7.0, 0.28, 0.28, 12.2, 'ivory', rz=ang_deg - 12)
    for zf in (2.85, 7.45, 11.45):
        box(wx, wy, zf, 0.10, 1.15, 2.25, 'glass', rz=ang_deg)
        box(wx, wy, zf - 1.18, 0.24, 1.32, 0.14, 'ivory', rz=ang_deg)
        box(wx, wy, zf + 1.18, 0.22, 1.32, 0.16, 'ivory', rz=ang_deg)
        box(wx, wy, zf, 0.16, 0.08, 2.25, 'ivory', rz=ang_deg)

# Smooth copper dome (stacked drums)
dome_rings = 10
dome_h = 4.8
for i in range(dome_rings):
    t0 = i / dome_rings
    t1 = (i + 1) / dome_rings
    r0 = (rr + 0.28) * math.cos(t0 * math.pi * 0.48)
    r1 = (rr + 0.28) * math.cos(t1 * math.pi * 0.48)
    z0 = 13.78 + dome_h * math.sin(t0 * math.pi * 0.5)
    z1 = 13.78 + dome_h * math.sin(t1 * math.pi * 0.5)
    drum(rx, ry, 0.5 * (z0 + z1), max(r0, 0.2), max(r1, 0.15), z1 - z0 + 0.04, 24, 'copper')

# Rotunda cupola / lantern
drum(rx, ry, 18.75, 1.15, 1.05, 0.42, 16, 'gold')
drum(rx, ry, 19.55, 0.92, 0.92, 1.25, 16, 'slate')
drum(rx, ry, 20.65, 1.08, 0.18, 1.05, 16, 'slate')
drum(rx, ry, 21.35, 0.22, 0.12, 0.45, 12, 'gold')
drum(rx, ry, 21.75, 0.06, 0.04, 0.5, 10, 'iron')


# ============================================================
# 4. UNEQUAL REAR WINGS
# ============================================================
# --- West Wing (longer, x = -17..-8.5, y = -4..20) ---
ww_cx, ww_cy, ww_w, ww_d = -12.75, 8.0, 8.5, 24.0
box(ww_cx, ww_cy, 0.35, ww_w + 0.3, ww_d + 0.2, 0.7, 'stone')
box(ww_cx, ww_cy, 6.95, ww_w, ww_d, 12.5, 'brick')
for zc in (5.35, 9.50, 13.38):
    box(ww_cx, ww_cy, zc, ww_w + 0.42, ww_d + 0.3, 0.34, 'ivory')
make_quoins(-17.0, 20.0, 0.7, 13.2, step=0.58)
make_quoins(-8.5, 20.0, 0.7, 13.2, step=0.58)

make_pitched_roof(ww_cx, ww_cy, 13.55, ww_d + 0.2, ww_w + 0.4, 3.8, axis='y', m_roof='slate', m_ridge='copper', seams=14)
make_chimney(-11.2, 1.5, 14.5, 3.4)
make_chimney(-11.2, 14.5, 14.5, 3.4)

for wy in (-0.8, 3.0, 6.8, 10.6, 14.4, 17.8):
    # East courtyard face (+X)
    make_window(-8.5, wy, 2.85, 1.5, 2.25, '+x', arched=True)
    make_window(-8.5, wy, 7.45, 1.5, 2.15, '+x', arched=False)
    make_window(-8.5, wy, 11.45, 1.5, 2.05, '+x', arched=False)
    # West outer face (-X)
    make_window(-17.0, wy, 2.85, 1.5, 2.25, '-x', arched=True)
    make_window(-17.0, wy, 7.45, 1.5, 2.15, '-x', arched=False)
    make_window(-17.0, wy, 11.45, 1.5, 2.05, '-x', arched=False)
# North gable windows (+Y)
for wx in (-14.5, -11.0):
    make_window(wx, 20.0, 2.85, 1.45, 2.25, '+y', arched=True)
    make_window(wx, 20.0, 7.45, 1.45, 2.15, '+y', arched=False)
    make_window(wx, 20.0, 11.45, 1.45, 2.05, '+y', arched=False)

# --- East Wing (shorter, x = 8.5..17, y = -4..12.5) ---
ew_cx, ew_cy, ew_w, ew_d = 12.75, 4.25, 8.5, 16.5
box(ew_cx, ew_cy, 0.35, ew_w + 0.3, ew_d + 0.2, 0.7, 'stone')
box(ew_cx, ew_cy, 6.95, ew_w, ew_d, 12.5, 'brick')
for zc in (5.35, 9.50, 13.38):
    box(ew_cx, ew_cy, zc, ew_w + 0.42, ew_d + 0.3, 0.34, 'ivory')
make_quoins(8.5, 12.5, 0.7, 13.2, step=0.58)
make_quoins(17.0, 12.5, 0.7, 13.2, step=0.58)

make_pitched_roof(ew_cx, ew_cy, 13.55, ew_d + 0.2, ew_w + 0.4, 3.8, axis='y', m_roof='slate', m_ridge='copper', seams=10)
make_chimney(14.3, 0.5, 14.5, 3.4)
make_chimney(14.3, 9.2, 14.5, 3.4)

for wy in (-0.8, 2.8, 6.4, 10.0):
    # West courtyard face (-X)
    make_window(8.5, wy, 2.85, 1.5, 2.25, '-x', arched=True)
    make_window(8.5, wy, 7.45, 1.5, 2.15, '-x', arched=False)
    make_window(8.5, wy, 11.45, 1.5, 2.05, '-x', arched=False)
    # East outer face (+X)
    make_window(17.0, wy, 2.85, 1.5, 2.25, '+x', arched=True)
    make_window(17.0, wy, 7.45, 1.5, 2.15, '+x', arched=False)
    make_window(17.0, wy, 11.45, 1.5, 2.05, '+x', arched=False)
# North gable windows (+Y)
for wx in (11.0, 14.5):
    make_window(wx, 12.5, 2.85, 1.45, 2.25, '+y', arched=True)
    make_window(wx, 12.5, 7.45, 1.45, 2.15, '+y', arched=False)
    make_window(wx, 12.5, 11.45, 1.45, 2.05, '+y', arched=False)


# ============================================================
# 5. GLASS BRIDGE  (spanning x = -8.5..8.5 at y = 6.2)
# ============================================================
br_y = 6.2
br_len = 17.0
br_d = 3.2
br_z = 6.0

# Bridge deck & steel truss beneath
box(0.0, br_y, br_z, br_len, br_d, 0.28, 'slate')
for sy in (-1, 1):
    ry_b = br_y + sy * (br_d * 0.5 - 0.1)
    box(0.0, ry_b, br_z - 0.22, br_len, 0.18, 0.22, 'iron')
    box(0.0, ry_b, br_z - 1.15, br_len, 0.18, 0.18, 'iron')
    for i in range(10):
        tx0 = -8.5 + 1.7 * i
        box(tx0 + 0.85, ry_b, br_z - 0.68, 1.85, 0.10, 0.10, 'iron', ry=28 if i % 2 == 0 else -28)
        box(tx0, ry_b, br_z - 0.68, 0.12, 0.14, 1.0, 'iron')

# Glass walls & iron mullions
for sy in (-1, 1):
    wy_b = br_y + sy * (br_d * 0.5 - 0.06)
    box(0.0, wy_b, br_z + 1.35, br_len, 0.08, 2.45, 'glass')
    box(0.0, wy_b, br_z + 2.58, br_len, 0.16, 0.16, 'iron')
    for i in range(13):
        mx = -8.5 + br_len * i / 12.0
        box(mx, wy_b, br_z + 1.35, 0.12, 0.16, 2.5, 'iron')

# Barrel-vault glass roof with arched copper ribs
segs_vault = 10
r_v = br_d * 0.5
for j in range(segs_vault):
    a0 = math.pi * j / segs_vault
    a1 = math.pi * (j + 1) / segs_vault
    am = 0.5 * (a0 + a1)
    py = br_y + r_v * math.cos(am)
    pz = br_z + 2.58 + r_v * math.sin(am)
    sw = 2.0 * r_v * math.sin(0.5 * math.pi / segs_vault) + 0.06
    deg = math.degrees(am) - 90.0
    box(0.0, py, pz, br_len, sw, 0.07, 'glass', rx=deg)
    for i in range(13):
        mx = -8.5 + br_len * i / 12.0
        box(mx, py, pz + 0.03, 0.12, sw + 0.04, 0.14, 'copper', rx=deg)


# ============================================================
# 6. SPIRAL STAIR  (courtyard, next to East Wing & bridge)
# ============================================================
sx_c, sy_c = 6.2, 10.6
st_r = 2.05
# Central iron pole
drum(sx_c, sy_c, 3.6, 0.18, 0.18, 7.2, 12, 'iron')
# 26 wooden treads spiraling from z=0.25 to z=6.25
n_steps = 26
for i in range(n_steps):
    ang_deg = 20.0 + i * 24.0
    ang = math.radians(ang_deg)
    tz = 0.25 + 6.0 * i / (n_steps - 1)
    tx_s = sx_c + st_r * 0.52 * math.cos(ang)
    ty_s = sy_c + st_r * 0.52 * math.sin(ang)
    box(tx_s, ty_s, tz, st_r * 0.98, 0.56, 0.14, 'wood', rz=ang_deg)
    # Outer baluster
    bx_s = sx_c + st_r * 0.95 * math.cos(ang)
    by_s = sy_c + st_r * 0.95 * math.sin(ang)
    box(bx_s, by_s, tz + 0.52, 0.06, 0.06, 1.0, 'iron')
    if i < n_steps - 1:
        ang2 = math.radians(20.0 + (i + 1) * 24.0)
        bx2 = sx_c + st_r * 0.95 * math.cos(ang2)
        by2 = sy_c + st_r * 0.95 * math.sin(ang2)
        box(0.5 * (bx_s + bx2), 0.5 * (by_s + by2), tz + 1.04, 0.08, 0.95, 0.08, 'iron', rz=ang_deg + 12)

# Landing connecting spiral stair to glass bridge / East Wing
box(7.35, 9.1, 6.0, 2.3, 2.4, 0.22, 'slate')

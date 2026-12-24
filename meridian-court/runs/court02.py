# Meridian Court - 3D Reconstruction (court02.py)
# Front faces -Y, Ground Z=0, Top view +Y up.
# Front range outer main walls: x=-17..17, y=-12..-4.
# Overall height including flagpole: 33.84 m.

PI = math.pi
DEG = PI / 180.0
MAX_H = 33.84

# ---------------------------------------------------------------------------
# Low-level geometric helpers
# ---------------------------------------------------------------------------

def rot_xy(dx, dy, deg):
    r = deg * DEG
    c = math.cos(r)
    s = math.sin(r)
    return dx * c - dy * s, dx * s + dy * c

def placed_box(ox, oy, oz, lx, ly, lz, w, d, h, m, rz=0.0, rx=0.0, ry=0.0):
    rx_p, ry_p = rot_xy(lx, ly, rz)
    box(ox + rx_p, oy + ry_p, oz + lz, w, d, h, m, rx=rx, ry=ry, rz=rz)

def box_between(x0, y0, z0, x1, y1, z1, m):
    box(
        (x0 + x1) * 0.5,
        (y0 + y1) * 0.5,
        (z0 + z1) * 0.5,
        abs(x1 - x0),
        abs(y1 - y0),
        abs(z1 - z0),
        m,
    )

def strut(x0, y0, z0, x1, y1, z1, t, m):
    dx = x1 - x0
    dy = y1 - y0
    dz = z1 - z0
    ln = math.sqrt(dx * dx + dy * dy + dz * dz)
    if ln < 1e-4:
        return
    cx = (x0 + x1) * 0.5
    cy = (y0 + y1) * 0.5
    cz = (z0 + z1) * 0.5
    horiz = math.sqrt(dx * dx + dy * dy)
    ry = -math.degrees(math.atan2(dz, horiz))
    rz = math.degrees(math.atan2(dy, dx))
    box(cx, cy, cz, ln, t, t, m, rx=0.0, ry=ry, rz=rz)

def quoin_column(x, y, z0, z1, size, height, n_deg, step_h=0.52):
    # Alternating ivory corner quoins along a vertical corner
    z = z0
    idx = 0
    while z + 0.15 < z1:
        hh = min(step_h - 0.08, z1 - z)
        if hh <= 0.05:
            break
        long_x = (idx % 2 == 0)
        wx = size * (1.42 if long_x else 0.92)
        dy = size * (0.92 if long_x else 1.42)
        box(x, y, z + hh * 0.5, wx, dy, hh, "ivory", rz=n_deg)
        z += step_h
        idx += 1

def quoin_corner(cx, cy, z0, z1, sx, sy, thick=0.14, step_h=0.54):
    # Crisp alternating quoins protruding slightly on both faces of a wall corner
    z = z0
    idx = 0
    while z + 0.12 < z1:
        hh = min(step_h - 0.08, z1 - z)
        if hh <= 0.04:
            break
        lx = 0.72 if (idx % 2 == 0) else 0.42
        ly = 0.42 if (idx % 2 == 0) else 0.72
        box(cx - sx * (lx * 0.5 - thick * 0.5), cy + sy * thick * 0.5, z + hh * 0.5, lx, thick, hh, "ivory")
        box(cx + sx * thick * 0.5, cy - sy * (ly * 0.5 - thick * 0.5), z + hh * 0.5, thick, ly, hh, "ivory")
        z += step_h
        idx += 1

# ---------------------------------------------------------------------------
# Reusable architectural details
# ---------------------------------------------------------------------------

def rect_window(cx, cy, z_sill, w, h, n_deg, recess=0.06, frame_t=0.10):
    # Local -Y faces outward at n_deg=0
    zc = z_sill + h * 0.5
    # Glazing
    placed_box(cx, cy, zc, 0.0, -recess * 0.4, 0.0, w, 0.10, h, "glass", rz=n_deg)
    # Outer ivory frame
    placed_box(cx, cy, z_sill - 0.06, 0.0, -0.14, 0.0, w + 0.28, 0.22, 0.12, "ivory", rz=n_deg)
    placed_box(cx, cy, z_sill + h + 0.09, 0.0, -0.13, 0.0, w + 0.26, 0.20, 0.18, "ivory", rz=n_deg)
    placed_box(cx, cy, zc, -(w * 0.5 + 0.06), -0.09, 0.0, 0.12, 0.14, h + 0.04, "ivory", rz=n_deg)
    placed_box(cx, cy, zc, (w * 0.5 + 0.06), -0.09, 0.0, 0.12, 0.14, h + 0.04, "ivory", rz=n_deg)
    # Keystone
    placed_box(cx, cy, z_sill + h + 0.14, 0.0, -0.17, 0.0, 0.22, 0.16, 0.26, "ivory", rz=n_deg)
    # Mullions
    placed_box(cx, cy, zc, 0.0, -0.08, 0.0, 0.06, 0.08, h, "ivory", rz=n_deg)
    placed_box(cx, cy, z_sill + h * 0.52, 0.0, -0.08, 0.0, w, 0.08, 0.06, "ivory", rz=n_deg)

def arched_window(cx, cy, z_sill, w, h, n_deg, segs=7):
    r = w * 0.5
    h_rect = max(0.3, h - r)
    zc_rect = z_sill + h_rect * 0.5
    z_spr = z_sill + h_rect
    # Lower glass rectangle
    placed_box(cx, cy, zc_rect, 0.0, -0.02, 0.0, w, 0.10, h_rect, "glass", rz=n_deg)
    # Upper arched glass approximation
    n_sl = 5
    for i in range(n_sl):
        t0 = i / n_sl
        t1 = (i + 1) / n_sl
        tm = (t0 + t1) * 0.5
        dz = tm * r
        hw = math.sqrt(max(0.01, r * r - dz * dz))
        sh = r / n_sl + 0.015
        placed_box(cx, cy, z_spr + dz, 0.0, -0.02, 0.0, hw * 2.0, 0.10, sh, "glass", rz=n_deg)
    # Sill & side jambs
    placed_box(cx, cy, z_sill - 0.06, 0.0, -0.14, 0.0, w + 0.28, 0.22, 0.12, "ivory", rz=n_deg)
    placed_box(cx, cy, zc_rect, -(r + 0.06), -0.09, 0.0, 0.12, 0.15, h_rect + 0.04, "ivory", rz=n_deg)
    placed_box(cx, cy, zc_rect, (r + 0.06), -0.09, 0.0, 0.12, 0.15, h_rect + 0.04, "ivory", rz=n_deg)
    # Arch surround blocks
    r_mid = r + 0.08
    for i in range(segs):
        a = PI * (i + 0.5) / segs
        lx = r_mid * math.cos(a)
        lz = r_mid * math.sin(a)
        ry_ang = -math.degrees(a)
        arc_h = (PI * r_mid / segs) * 1.12
        placed_box(cx, cy, z_spr + lz, lx, -0.10, 0.0, 0.18, 0.16, arc_h, "ivory", rz=n_deg, ry=ry_ang)
    # Keystone
    placed_box(cx, cy, z_spr + r + 0.12, 0.0, -0.15, 0.0, 0.22, 0.18, 0.26, "ivory", rz=n_deg)
    # Mullions
    placed_box(cx, cy, z_sill + h * 0.44, 0.0, -0.07, 0.0, 0.06, 0.08, h * 0.88, "ivory", rz=n_deg)
    placed_box(cx, cy, z_spr, 0.0, -0.07, 0.0, w + 0.04, 0.08, 0.07, "ivory", rz=n_deg)
    placed_box(cx, cy, z_sill + h_rect * 0.50, 0.0, -0.07, 0.0, w, 0.08, 0.06, "ivory", rz=n_deg)

def pitched_roof_ew(x0, x1, y0, y1, z_eave, z_ridge, overhang_x=0.35, overhang_y=0.42, rib_step=1.6, copper_ridge=True, dormers=False):
    xc = (x0 + x1) * 0.5
    yc = (y0 + y1) * 0.5
    half_y = (y1 - y0) * 0.5 + overhang_y
    rise = z_ridge - z_eave
    slope_len = math.sqrt(half_y * half_y + rise * rise)
    pitch = math.degrees(math.atan2(rise, half_y))
    len_x = (x1 - x0) + 2.0 * overhang_x
    t = 0.24
    # South slope (-Y, slopes up toward +Y)
    box(xc, yc - half_y * 0.5, z_eave + rise * 0.5, len_x, slope_len, t, "slate", rx=pitch)
    # North slope (+Y, slopes down toward +Y)
    box(xc, yc + half_y * 0.5, z_eave + rise * 0.5, len_x, slope_len, t, "slate", rx=-pitch)
    # Standing seam ribs on both slopes
    x = x0 - overhang_x + 0.6
    while x < x1 + overhang_x - 0.3:
        box(x, yc - half_y * 0.5, z_eave + rise * 0.5 + 0.14, 0.06, slope_len * 0.99, 0.07, "iron", rx=pitch)
        box(x, yc + half_y * 0.5, z_eave + rise * 0.5 + 0.14, 0.06, slope_len * 0.99, 0.07, "iron", rx=-pitch)
        x += rib_step
    # Ridge cap
    box(xc, yc, z_ridge + 0.16, len_x + 0.06, 0.30, 0.26, "copper" if copper_ridge else "slate")
    # Eave fascia trims
    box(xc, yc - half_y + 0.05, z_eave + 0.02, len_x, 0.16, 0.22, "copper")
    box(xc, yc + half_y - 0.05, z_eave + 0.02, len_x, 0.16, 0.22, "copper")

def pitched_roof_ns(x0, x1, y0, y1, z_eave, z_ridge, overhang_x=0.40, overhang_y=0.38, rib_step=1.6, gable_north=True):
    xc = (x0 + x1) * 0.5
    yc = (y0 + y1) * 0.5
    half_x = (x1 - x0) * 0.5 + overhang_x
    rise = z_ridge - z_eave
    slope_len = math.sqrt(half_x * half_x + rise * rise)
    pitch = math.degrees(math.atan2(rise, half_x))
    len_y = (y1 - y0) + overhang_y
    cy_roof = y0 + len_y * 0.5
    t = 0.24
    # West slope (-X, slopes up toward +X)
    box(xc - half_x * 0.5, cy_roof, z_eave + rise * 0.5, slope_len, len_y, t, "slate", ry=-pitch)
    # East slope (+X, slopes down toward +X)
    box(xc + half_x * 0.5, cy_roof, z_eave + rise * 0.5, slope_len, len_y, t, "slate", ry=pitch)
    # Standing seam ribs
    y = y0 + 0.8
    while y < y1 + overhang_y - 0.3:
        box(xc - half_x * 0.5, y, z_eave + rise * 0.5 + 0.14, slope_len * 0.99, 0.06, 0.07, "iron", ry=-pitch)
        box(xc + half_x * 0.5, y, z_eave + rise * 0.5 + 0.14, slope_len * 0.99, 0.06, 0.07, "iron", ry=pitch)
        y += rib_step
    # Ridge cap
    box(xc, cy_roof, z_ridge + 0.16, 0.30, len_y + 0.06, 0.26, "copper")
    # Eave fascia
    box(xc - half_x + 0.05, cy_roof, z_eave + 0.02, 0.16, len_y, 0.22, "copper")
    box(xc + half_x - 0.05, cy_roof, z_eave + 0.02, 0.16, len_y, 0.22, "copper")
    # Brick gable fill + bargeboards at north end
    if gable_north:
        n_sl = 12
        wx_full = x1 - x0
        for i in range(n_sl):
            t0 = i / n_sl
            t1 = (i + 1) / n_sl
            tm = (t0 + t1) * 0.5
            zw = z_eave + tm * rise
            w_sl = wx_full * (1.0 - tm)
            if w_sl > 0.15:
                box(xc, y1 - 0.30, zw, w_sl, 0.60, rise / n_sl + 0.05, "brick")
        # Ivory bargeboard trim at north gable
        box(xc - half_x * 0.5, y1 + overhang_y - 0.08, z_eave + rise * 0.5 - 0.06, slope_len + 0.15, 0.16, 0.26, "ivory", ry=-pitch)
        box(xc + half_x * 0.5, y1 + overhang_y - 0.08, z_eave + rise * 0.5 - 0.06, slope_len + 0.15, 0.16, 0.26, "ivory", ry=pitch)
        # Small circular gable vent/oculus
        drum(xc, y1 + 0.02, z_eave + rise * 0.42, 0.38, 0.38, 0.16, 16, "ivory")
        box(xc, y1 + 0.02, z_eave + rise * 0.42, 0.46, 0.20, 0.46, "brick")
        box(xc, y1 + 0.02, z_eave + rise * 0.42, 0.85, 0.24, 0.14, "ivory")

def chimney(cx, cy, z_base, z_top, w=1.05, d=1.05):
    h = z_top - z_base
    box(cx, cy, z_base + h * 0.5, w, d, h, "brick")
    box(cx, cy, z_top + 0.12, w + 0.24, d + 0.24, 0.24, "ivory")
    box(cx, cy, z_top + 0.30, w + 0.10, d + 0.10, 0.16, "ivory")
    # Chimney pots
    drum(cx - w * 0.22, cy, z_top + 0.54, 0.14, 0.11, 0.34, 12, "brick")
    drum(cx + w * 0.22, cy, z_top + 0.54, 0.14, 0.11, 0.34, 12, "brick")

def dormer(cx, y_front, z_base, width=2.2, depth=3.1, wall_h=1.95, roof_rise=0.95):
    # Body extending north into main roof slope
    box(cx, y_front + depth * 0.5, z_base + wall_h * 0.5, width, depth, wall_h, "brick")
    # Front ivory framing and pilasters
    box(cx, y_front + 0.04, z_base + wall_h * 0.5, width + 0.16, 0.16, wall_h + 0.04, "ivory")
    # Recessed window
    box(cx, y_front - 0.04, z_base + wall_h * 0.48, width - 0.55, 0.10, wall_h - 0.50, "glass")
    box(cx, y_front - 0.08, z_base + wall_h * 0.48, 0.07, 0.08, wall_h - 0.46, "ivory")
    box(cx, y_front - 0.08, z_base + wall_h * 0.48, width - 0.50, 0.08, 0.07, "ivory")
    box(cx, y_front - 0.10, z_base + 0.22, width - 0.35, 0.20, 0.12, "ivory")
    # Triangular pediment fill on front face
    z_eave = z_base + wall_h
    n_sl = 6
    for i in range(n_sl):
        tm = (i + 0.5) / n_sl
        w_sl = width * (1.0 - tm)
        if w_sl > 0.1:
            box(cx, y_front + 0.04, z_eave + tm * roof_rise, w_sl, 0.18, roof_rise / n_sl + 0.03, "ivory")
    # Copper gabled dormer roof
    hw = width * 0.5 + 0.26
    slope_len = math.sqrt(hw * hw + roof_rise * roof_rise)
    pitch = math.degrees(math.atan2(roof_rise, hw))
    box(cx - hw * 0.5, y_front + depth * 0.5 - 0.08, z_eave + roof_rise * 0.5, slope_len, depth + 0.36, 0.16, "copper", ry=-pitch)
    box(cx + hw * 0.5, y_front + depth * 0.5 - 0.08, z_eave + roof_rise * 0.5, slope_len, depth + 0.36, 0.16, "copper", ry=pitch)
    box(cx, y_front + depth * 0.5 - 0.08, z_eave + roof_rise + 0.08, 0.20, depth + 0.40, 0.16, "copper")

def balcony(cx, y_wall, z_floor, width, depth=1.05, n_deg=0.0):
    # Stone/ivory floor slab
    placed_box(cx, y_wall, z_floor, 0.0, -depth * 0.5, 0.0, width, depth, 0.20, "ivory", rz=n_deg)
    # Decorative corbels underneath
    n_corb = max(3, int(width / 1.1) + 1)
    for i in range(n_corb):
        lx = -width * 0.44 + (width * 0.88) * i / max(1, n_corb - 1)
        placed_box(cx, y_wall, z_floor - 0.26, lx, -depth * 0.32, 0.0, 0.20, depth * 0.55, 0.32, "ivory", rz=n_deg)
        placed_box(cx, y_wall, z_floor - 0.52, lx, -depth * 0.18, 0.0, 0.16, depth * 0.30, 0.22, "ivory", rz=n_deg)
    # Wrought iron railing
    rail_h = 0.92
    placed_box(cx, y_wall, z_floor + rail_h, 0.0, -depth + 0.06, 0.0, width, 0.08, 0.08, "iron", rz=n_deg)
    placed_box(cx, y_wall, z_floor + 0.18, 0.0, -depth + 0.06, 0.0, width, 0.06, 0.06, "iron", rz=n_deg)
    placed_box(cx, y_wall, z_floor + rail_h, -width * 0.5 + 0.04, -depth * 0.5, 0.0, 0.08, depth, 0.08, "iron", rz=n_deg)
    placed_box(cx, y_wall, z_floor + rail_h, width * 0.5 - 0.04, -depth * 0.5, 0.0, 0.08, depth, 0.08, "iron", rz=n_deg)
    n_bal = max(6, int(width / 0.28))
    for i in range(n_bal + 1):
        lx = -width * 0.5 + 0.05 + (width - 0.10) * i / n_bal
        placed_box(cx, y_wall, z_floor + 0.10 + rail_h * 0.5, lx, -depth + 0.06, 0.0, 0.045, 0.045, rail_h, "iron", rz=n_deg)
    # Side balusters
    for sx in (-1.0, 1.0):
        lx = sx * (width * 0.5 - 0.04)
        for j in range(3):
            ly = -0.22 - j * (depth - 0.32) * 0.5
            placed_box(cx, y_wall, z_floor + 0.10 + rail_h * 0.5, lx, ly, 0.0, 0.045, 0.045, rail_h, "iron", rz=n_deg)

# ---------------------------------------------------------------------------
# 1. FRONT RANGE (x=-17..17, y=-12..-4, z=0..11.4, ridge z=15.6)
# ---------------------------------------------------------------------------

def build_front_range():
    y0, y1 = -12.0, -4.0
    yc = -8.0
    depth = 8.0
    z_eave = 11.4
    z_ridge = 15.6
    z_spring = 2.15
    arch_r = 2.00
    arch_centers = [-6.1, -0.7, 4.7]

    # Ground floor solid piers between real through-arches
    pier_spans = [
        (-17.0, -8.1),
        (-4.1, -2.7),
        (1.3, 2.7),
        (6.7, 17.0),
    ]
    for px0, px1 in pier_spans:
        pw = px1 - px0
        pxc = (px0 + px1) * 0.5
        # Brick pier full depth
        box(pxc, yc, z_spring * 0.5, pw, depth, z_spring, "brick")
        # Stone plinth base along front & back
        box(pxc, yc, 0.36, pw + 0.14, depth + 0.14, 0.72, "stone")

    # Real through-arch spandrels & stone/ivory barrel vaults (z_spring .. z_spring+arch_r)
    z_crown = z_spring + arch_r
    n_sl = 12
    for ac in arch_centers:
        for i in range(n_sl):
            t0 = i / n_sl
            t1 = (i + 1) / n_sl
            tm = (t0 + t1) * 0.5
            dz = tm * arch_r
            hw = math.sqrt(max(0.0, arch_r * arch_r - dz * dz))
            sh = arch_r / n_sl + 0.025
            sp_w = arch_r - hw
            if sp_w > 0.04:
                # Left & right spandrel fill full depth y=-12..-4
                box(ac - arch_r + sp_w * 0.5, yc, z_spring + dz, sp_w, depth, sh, "brick")
                box(ac + arch_r - sp_w * 0.5, yc, z_spring + dz, sp_w, depth, sh, "brick")
        # Inner ivory voussoir arch ring (front & back faces + continuous vault liner)
        n_v = 14
        r_mid = arch_r + 0.12
        for i in range(n_v):
            a = PI * (i + 0.5) / n_v
            lx = r_mid * math.cos(a)
            lz = r_mid * math.sin(a)
            ry_ang = -math.degrees(a)
            arc_h = (PI * r_mid / n_v) * 1.12
            # Front and back prominent ivory voussoir frames
            box(ac + lx, y0 - 0.06, z_spring + lz, 0.32, 0.24, arc_h, "ivory", ry=ry_ang)
            box(ac + lx, y1 + 0.06, z_spring + lz, 0.32, 0.24, arc_h, "ivory", ry=ry_ang)
            # Continuous inner stone vault liner inside through-arch
            r_in = arch_r + 0.03
            box(ac + r_in * math.cos(a), yc, z_spring + r_in * math.sin(a), 0.14, depth - 0.08, (PI * r_in / n_v) * 1.08, "stone", ry=ry_ang)
        # Ivory keystones
        box(ac, y0 - 0.14, z_crown + 0.16, 0.38, 0.28, 0.50, "ivory")
        box(ac, y1 + 0.14, z_crown + 0.16, 0.38, 0.28, 0.50, "ivory")
        # Ivory quoins lining both inner jambs of each through-arch
        for sx in (-1.0, 1.0):
            quoin_corner(ac + sx * arch_r, y0, 0.72, z_spring + 0.05, -sx, -1.0, thick=0.14, step_h=0.46)
            quoin_corner(ac + sx * arch_r, y1, 0.72, z_spring + 0.05, -sx, 1.0, thick=0.14, step_h=0.46)
        # Decorative wrought-iron transom lattice inside arch top (seen in front elevation!)
        for yy in (y0 + 0.45, y1 - 0.45):
            # Horizontal iron tie beam near spring line
            box(ac, yy, z_spring + 0.90, arch_r * 1.78, 0.08, 0.08, "iron")
            # X-bracing diagonals in upper transom
            n_x = 4
            span_w = arch_r * 1.66
            for k in range(n_x):
                xa = ac - span_w * 0.5 + k * (span_w / n_x)
                xb = xa + (span_w / n_x)
                strut(xa, yy, z_spring + 0.92, xb, yy, z_spring + 1.50, 0.045, "iron")
                strut(xa, yy, z_spring + 1.50, xb, yy, z_spring + 0.92, 0.045, "iron")

    # Upper solid brick wall above arch crowns (z_crown .. z_eave)
    box(0.0, yc, (z_crown + z_eave) * 0.5, 34.0, depth, z_eave - z_crown, "brick")

    # Horizontal ivory stringcourses & cornice around front range
    for zs, bh, out in ((4.42, 0.24, 0.20), (7.86, 0.22, 0.18), (11.18, 0.26, 0.26), (11.40, 0.24, 0.38)):
        box(0.0, yc, zs, 34.0 + out * 2.0, depth + out * 2.0, bh, "ivory")

    # West end edge corner quoins (x=-17, y=-12) visible to left of tower
    quoin_corner(-17.0, y0, 0.72, z_eave, -1.0, -1.0, thick=0.14, step_h=0.52)

    # Edge windows on extreme left of front range (west of clock tower, x=-16.05)
    arched_window(-16.05, y0, 1.05, 1.05, 2.35, 0.0)
    arched_window(-16.05, y0, 4.95, 1.05, 2.25, 0.0)
    rect_window(-16.05, y0, 8.35, 1.05, 2.10, 0.0)

    # 6 window bays on south (-Y) and north (+Y) faces between tower & rotunda
    bay_xs = [-7.5, -4.5, -1.5, 1.5, 4.5, 7.5]
    for bx in bay_xs:
        # South facade (facing -Y, n_deg=0)
        arched_window(bx, y0, 4.95, 1.38, 2.30, 0.0)
        rect_window(bx, y0, 8.35, 1.38, 2.15, 0.0)
        # Vertical brick pilasters with subtle ivory accent caps
        # North courtyard facade (facing +Y, n_deg=180)
        arched_window(bx, y1, 4.95, 1.38, 2.30, 180.0)
        rect_window(bx, y1, 8.35, 1.38, 2.15, 180.0)

    # 2 wrought-iron balconies on south facade above left & right arches
    balcony(-6.1, y0, 4.52, 4.6, depth=1.02, n_deg=0.0)
    balcony(4.7, y0, 4.52, 4.6, depth=1.02, n_deg=0.0)

    # Front range pitched slate roof (E-W)
    pitched_roof_ew(-17.0, 17.0, y0, y1, z_eave, z_ridge, overhang_x=0.35, overhang_y=0.42, rib_step=1.55)

    # 3 copper-roofed dormers centered over the 3 arches (south slope only)
    for ac in arch_centers:
        dormer(ac, y0 + 0.85, z_eave + 0.45, width=2.25, depth=3.20, wall_h=1.95, roof_rise=0.95)

# ---------------------------------------------------------------------------
# 2. UNEQUAL WINGS (West wing longer, East wing shorter)
# ---------------------------------------------------------------------------

def build_wing(x0, x1, y0, y1, z_eave, z_ridge, is_west):
    xc = (x0 + x1) * 0.5
    yc = (y0 + y1) * 0.5
    w = x1 - x0
    d = y1 - y0

    # Stone plinth & main brick box
    box(xc, yc, 0.36, w + 0.14, d + 0.14, 0.72, "stone")
    box(xc, yc, z_eave * 0.5, w, d, z_eave, "brick")

    # Ivory horizontal belt courses & cornice
    for zs, bh, out in ((4.25, 0.22, 0.16), (7.55, 0.20, 0.15), (z_eave - 0.18, 0.22, 0.22), (z_eave + 0.02, 0.20, 0.34)):
        box(xc, yc, zs, w + out * 2.0, d + out * 2.0, bh, "ivory")

    # Corner quoins at north corners
    quoin_corner(x0, y1, 0.72, z_eave - 0.15, -1.0, 1.0, thick=0.14, step_h=0.52)
    quoin_corner(x1, y1, 0.72, z_eave - 0.15, 1.0, 1.0, thick=0.14, step_h=0.52)

    # Pitched slate roof (N-S) with brick north gable
    pitched_roof_ns(x0, x1, y0, y1, z_eave, z_ridge, overhang_x=0.40, overhang_y=0.38, rib_step=1.60, gable_north=True)

    # North gable end (+Y) windows: 2 bays wide
    gx_offs = [-1.85, 1.85]
    for gx in gx_offs:
        arched_window(xc + gx, y1, 1.05, 1.45, 2.55, 180.0)
        rect_window(xc + gx, y1, 4.78, 1.45, 2.15, 180.0)
        rect_window(xc + gx, y1, 8.05, 1.45, 2.05, 180.0)

    # Side wall windows
    if is_west:
        # West wing: y=-4..18 (length 22m) -> 5 bays
        side_ys = [-1.1, 3.1, 7.3, 11.5, 15.6]
        for sy in side_ys:
            # Outer west wall (-X, n_deg=-90)
            arched_window(x0, sy, 1.05, 1.50, 2.55, -90.0)
            rect_window(x0, sy, 4.78, 1.50, 2.15, -90.0)
            rect_window(x0, sy, 8.05, 1.50, 2.05, -90.0)
            # Inner courtyard wall (+X, n_deg=90)
            arched_window(x1, sy, 1.05, 1.50, 2.55, 90.0)
            if abs(sy - 4.4) > 2.2:
                rect_window(x1, sy, 4.78, 1.50, 2.15, 90.0)
                rect_window(x1, sy, 8.05, 1.50, 2.05, 90.0)
        # 2 chimneys on east slope (visible in top view!)
        chimney(xc + 1.55, 2.0, z_ridge - 1.2, z_ridge + 1.55, w=1.08, d=1.08)
        chimney(xc + 1.55, 13.0, z_ridge - 1.2, z_ridge + 1.55, w=1.08, d=1.08)
        # 2 courtyard balconies flanking the glass bridge on +X face (seen in top view!)
        balcony(x1, -1.0, 4.35, 4.6, depth=0.95, n_deg=90.0)
        balcony(x1, 12.2, 4.35, 6.8, depth=0.95, n_deg=90.0)
    else:
        # East wing: y=-4..10 (length 14m) -> 3 bays
        side_ys = [-0.8, 3.3, 7.3]
        for sy in side_ys:
            # Outer east wall (+X, n_deg=90)
            arched_window(x1, sy, 1.05, 1.50, 2.55, 90.0)
            rect_window(x1, sy, 4.78, 1.50, 2.15, 90.0)
            rect_window(x1, sy, 8.05, 1.50, 2.05, 90.0)
            # Inner courtyard wall (-X, n_deg=-90)
            arched_window(x0, sy, 1.05, 1.50, 2.55, -90.0)
            if abs(sy - 4.4) > 2.0:
                rect_window(x0, sy, 4.78, 1.50, 2.15, -90.0)
                rect_window(x0, sy, 8.05, 1.50, 2.05, -90.0)
        # 2 chimneys on east slope (visible in top view!)
        chimney(xc + 1.55, 0.2, z_ridge - 1.2, z_ridge + 1.55, w=1.08, d=1.08)
        chimney(xc + 1.55, 7.0, z_ridge - 1.2, z_ridge + 1.55, w=1.08, d=1.08)

# ---------------------------------------------------------------------------
# 3. CLOCK TOWER (center x=-12.0, y=-11.8, width 6.0x6.0, top z=33.84)
# ---------------------------------------------------------------------------

def clock_face(cx, cy, cz, r, n_deg):
    # Slate dial background
    placed_box(cx, cy, cz, 0.0, -0.02, 0.0, r * 1.98, 0.08, r * 1.98, "slate", rz=n_deg)
    # Round slate disc using thin horizontal boxes? Better: segmented bezel + drum facing?
    # Since drum is vertical, build a crisp circular dial with 16 wedge/chord slabs facing n_deg!
    n_seg = 16
    for i in range(n_seg):
        a = 2.0 * PI * i / n_seg
        # Radial gold rim segment
        lx = r * math.cos(a)
        lz = r * math.sin(a)
        placed_box(cx, cy, cz + lz, lx, -0.08, 0.0, 0.20, 0.14, (2.0 * PI * r / n_seg) * 1.15, "gold", rz=n_deg, ry=-math.degrees(a))
        # Dark slate inner radial slab filling the dial disc cleanly
        placed_box(cx, cy, cz + lz * 0.48, lx * 0.48, -0.03, 0.0, r * 0.96, 0.08, (2.0 * PI * r / n_seg) * 0.60, "slate", rz=n_deg, ry=-math.degrees(a))
    # 12 gold hour tick marks
    for i in range(12):
        a = 2.0 * PI * i / 12.0
        rt = r * 0.80
        tl = 0.34 if (i % 3 == 0) else 0.22
        tw = 0.10 if (i % 3 == 0) else 0.06
        placed_box(cx, cy, cz + rt * math.sin(a), rt * math.cos(a), -0.11, 0.0, tl, 0.08, tw, "gold", rz=n_deg, ry=-math.degrees(a))
    # Center boss
    placed_box(cx, cy, cz, 0.0, -0.15, 0.0, 0.26, 0.12, 0.26, "gold", rz=n_deg)
    # Hour hand (~10 o'clock = 150 deg from +X)
    ha = 148.0 * DEG
    hl = r * 0.50
    placed_box(cx, cy, cz + hl * 0.5 * math.sin(ha), hl * 0.5 * math.cos(ha), -0.13, 0.0, hl, 0.06, 0.13, "gold", rz=n_deg, ry=-148.0)
    # Minute hand (~2 o'clock = 32 deg from +X)
    ma = 32.0 * DEG
    ml = r * 0.72
    placed_box(cx, cy, cz + ml * 0.5 * math.sin(ma), ml * 0.5 * math.cos(ma), -0.14, 0.0, ml, 0.06, 0.09, "gold", rz=n_deg, ry=-32.0)

def build_clock_tower():
    cx, cy = -12.0, -11.8
    w = 6.0
    hw = w * 0.5

    # Stone base plinth
    box(cx, cy, 0.40, w + 0.28, w + 0.28, 0.80, "stone")

    # Main brick tower shaft (z=0.8..19.6)
    box(cx, cy, 10.20, w, w, 18.80, "brick")

    # Alternating ivory corner quoins on all 4 corners (z=0.8..19.6)
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            quoin_corner(cx + sx * hw, cy + sy * hw, 0.80, 19.60, sx, sy, thick=0.16, step_h=0.54)

    # Ivory stringcourses separating the 4 window stories + clock story
    for zs, bh, out in (
        (4.30, 0.24, 0.18),
        (7.85, 0.24, 0.18),
        (11.40, 0.24, 0.18),
        (15.00, 0.28, 0.22),
    ):
        box(cx, cy, zs, w + out * 2.0, w + out * 2.0, bh, "ivory")

    # 4 floors of paired arched windows on exposed faces
    floor_sills = [1.05, 4.75, 8.30, 11.85]
    faces = [(0.0, 0.0, -hw), (90.0, hw, 0.0), (180.0, 0.0, hw), (-90.0, -hw, 0.0)]
    for fi, zs in enumerate(floor_sills):
        for nd, ox, oy in faces:
            # Skip buried faces on lower floors inside front range
            if nd == 180.0 and zs < 11.4:
                continue
            if nd == 90.0 and zs < 11.4:
                continue
            for side in (-1.15, 1.15):
                lx, ly = rot_xy(side, 0.0, nd)
                arched_window(cx + ox + lx, cy + oy + ly, zs, 1.40, 2.55, nd)

    # Clock story (z=15.0..19.6): 4 large circular clock dials with gold ticks & hands
    z_clk = 17.30
    for nd, ox, oy in faces:
        clock_face(cx + ox, cy + oy, z_clk, 1.72, nd)

    # Bold projecting cornice & belfry balcony deck (z=19.6..20.15)
    box(cx, cy, 19.72, w + 0.56, w + 0.56, 0.26, "ivory")
    box(cx, cy, 19.98, w + 0.90, w + 0.90, 0.28, "stone")

    # Open belfry balustrade (iron railing around all 4 sides)
    z_deck = 20.12
    rb = hw + 0.34
    rail_h = 0.95
    for nd in (0.0, 90.0, 180.0, -90.0):
        placed_box(cx, cy, z_deck + rail_h, 0.0, -rb, 0.0, rb * 2.0, 0.08, 0.08, "iron", rz=nd)
        placed_box(cx, cy, z_deck + 0.16, 0.0, -rb, 0.0, rb * 2.0, 0.07, 0.07, "iron", rz=nd)
        n_b = 14
        for i in range(n_b + 1):
            lx = -rb + 2.0 * rb * i / n_b
            placed_box(cx, cy, z_deck + rail_h * 0.5, lx, -rb, 0.0, 0.05, 0.05, rail_h, "iron", rz=nd)

    # Open belfry ivory corner piers (z=20.12..23.05) + semicircular open arches
    p_off = 2.25
    z_btop = 23.05
    z_barch = 21.65
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            box(cx + sx * p_off, cy + sy * p_off, (z_deck + z_btop) * 0.5, 0.72, 0.72, z_btop - z_deck, "ivory")
    # Open semicircular ivory arches on all 4 sides of belfry
    ar = p_off - 0.36
    for nd in (0.0, 90.0, 180.0, -90.0):
        n_seg = 10
        for i in range(n_seg):
            a = PI * (i + 0.5) / n_seg
            lx = ar * math.cos(a)
            lz = (ar * 0.65) * math.sin(a)
            ry_a = -math.degrees(math.atan2(0.65 * math.cos(a), math.sin(a))) + 90.0
            placed_box(cx, cy, z_barch + lz, lx, -p_off, 0.0, 0.30, 0.56, 0.56, "ivory", rz=nd, ry=ry_a)
        # Upper belfry arch spandrel lintel
        placed_box(cx, cy, z_btop - 0.22, 0.0, -p_off, 0.0, p_off * 2.0 + 0.72, 0.72, 0.44, "ivory", rz=nd)

    # Hanging gold bell suspended inside open belfry
    drum(cx, cy, 21.05, 1.08, 0.80, 0.55, 24, "gold")
    drum(cx, cy, 21.60, 0.80, 0.52, 0.60, 24, "gold")
    drum(cx, cy, 22.02, 0.52, 0.24, 0.28, 24, "gold")
    # Iron yoke & clapper
    box(cx, cy, 22.28, 2.2, 0.16, 0.16, "iron")
    drum(cx, cy, 20.85, 0.12, 0.12, 0.28, 12, "iron")

    # Belfry cornice cap
    box(cx, cy, 23.18, w + 0.50, w + 0.50, 0.28, "slate")

    # Lower flared copper pyramidal skirt roof (z=23.32..25.32)
    drum(cx, cy, 23.48, 4.95, 4.70, 0.32, 4, "copper", phase=45.0)
    drum(cx, cy, 24.42, 4.70, 2.75, 1.68, 4, "copper", phase=45.0)
    drum(cx, cy, 25.30, 2.75, 2.40, 0.22, 4, "slate", phase=45.0)

    # Octagonal ivory lantern drum (z=25.41..26.82)
    drum(cx, cy, 26.12, 1.98, 1.94, 1.42, 8, "ivory", phase=22.5)
    drum(cx, cy, 26.82, 2.10, 2.02, 0.18, 8, "slate", phase=22.5)

    # Tall tapered octagonal copper spire (z=26.90..31.80)
    drum(cx, cy, 29.35, 2.08, 0.16, 4.90, 8, "copper", phase=22.5)

    # Gold finial collar & orb at spire apex (z=31.80..32.16)
    drum(cx, cy, 31.86, 0.28, 0.20, 0.22, 16, "gold")
    drum(cx, cy, 32.04, 0.22, 0.10, 0.16, 16, "gold")

    # Iron flagpole reaching EXACTLY z=33.84
    fp_z0 = 31.80
    fp_h = MAX_H - fp_z0
    drum(cx, cy, fp_z0 + fp_h * 0.5, 0.055, 0.045, fp_h, 12, "iron")

    # Red flag pointing +X near top of flagpole
    box(cx + 0.82, cy, 33.18, 1.56, 0.06, 0.78, "red")

# ---------------------------------------------------------------------------
# 4. CORNER ROTUNDA (center x=13.0, y=-12.0, radius=4.2)
# ---------------------------------------------------------------------------

def build_rotunda():
    cx, cy = 13.0, -12.0
    r = 4.20
    z_eave = 11.40

    # Stone plinth base
    drum(cx, cy, 0.40, r + 0.22, r + 0.22, 0.80, 32, "stone")

    # Main 3-story brick cylinder
    drum(cx, cy, 6.10, r, r, 10.60, 32, "brick")

    # Horizontal ivory belt courses & cornice rings
    for zs, bh, rr in (
        (0.84, 0.16, r + 0.18),
        (4.42, 0.24, r + 0.18),
        (7.86, 0.22, r + 0.16),
        (11.18, 0.24, r + 0.26),
        (11.40, 0.24, r + 0.38),
    ):
        drum(cx, cy, zs, rr, rr, bh, 32, "ivory")

    # 3 floors of curved arched windows around exposed perimeter
    # Angle 0=+X, -90=-Y, +90=+Y, 180=-X. Hidden sector inside front range is ~115..165 deg.
    n_pos = 16
    floor_sills = [1.08, 4.95, 8.35]
    for i in range(n_pos):
        ang_deg = -180.0 + i * (360.0 / n_pos)
        # Skip windows buried inside the front range & east wing intersection
        if 82.0 < ang_deg < 172.0:
            continue
        ang_rad = ang_deg * DEG
        wx = cx + r * math.cos(ang_rad)
        wy = cy + r * math.sin(ang_rad)
        # outward normal at ang_deg corresponds to rz = ang_deg + 90
        rz = ang_deg + 90.0
        for zs in floor_sills:
            arched_window(wx, wy, zs, 1.12, 2.35, rz, segs=6)

    # Smooth multi-ring copper dome (z=11.40..16.80)
    z_dbase = 11.48
    drum(cx, cy, z_dbase + 0.16, r + 0.42, r + 0.36, 0.32, 32, "slate")
    n_rings = 10
    dome_h = 5.15
    z0_d = z_dbase + 0.30
    for i in range(n_rings):
        t0 = i / n_rings
        t1 = (i + 1) / n_rings
        a0 = t0 * (PI * 0.44)
        a1 = t1 * (PI * 0.44)
        r0 = (r + 0.25) * math.cos(a0)
        r1 = (r + 0.25) * math.cos(a1)
        za = z0_d + dome_h * math.sin(a0)
        zb = z0_d + dome_h * math.sin(a1)
        drum(cx, cy, (za + zb) * 0.5, max(0.20, r0), max(0.20, r1), zb - za + 0.03, 32, "copper")

    # Cupola / lantern atop dome (z=16.80..20.10)
    drum(cx, cy, 16.95, 1.24, 1.18, 0.30, 16, "gold")
    drum(cx, cy, 17.65, 1.00, 1.00, 1.15, 16, "slate")
    # Small glass lantern panels
    for i in range(8):
        a = i * (2.0 * PI / 8.0)
        placed_box(cx + 0.96 * math.cos(a), cy + 0.96 * math.sin(a), 17.65, 0.0, 0.0, 0.0, 0.36, 0.10, 0.72, "glass", rz=math.degrees(a) + 90.0)
    drum(cx, cy, 18.28, 1.18, 1.12, 0.16, 16, "gold")
    drum(cx, cy, 18.88, 1.22, 0.14, 1.08, 16, "slate")
    drum(cx, cy, 19.52, 0.22, 0.14, 0.22, 12, "gold")
    drum(cx, cy, 19.86, 0.08, 0.04, 0.50, 12, "gold")

# ---------------------------------------------------------------------------
# 5. GLASS BRIDGE (x=-9..9, y=2.6..6.2, deck z=6.8, barrel vault top z=11.4)
# ---------------------------------------------------------------------------

def build_glass_bridge():
    x0, x1 = -9.0, 9.0
    xc = 0.0
    ln = x1 - x0
    y0, y1 = 2.6, 6.2
    yc = (y0 + y1) * 0.5
    d = y1 - y0
    hd = d * 0.5

    z_truss_bot = 5.85
    z_deck = 6.80
    z_eave = 9.55

    # Floor deck & side fascias
    box(xc, yc, z_deck, ln, d + 0.10, 0.24, "iron")
    box(xc, y0 - 0.06, z_deck + 0.04, ln, 0.14, 0.30, "gold")
    box(xc, y1 + 0.06, z_deck + 0.04, ln, 0.14, 0.30, "gold")

    # Under-deck open iron lattice truss along both south & north edges
    n_bay = 12
    dx = ln / n_bay
    for yy in (y0 + 0.12, y1 - 0.12):
        box(xc, yy, z_truss_bot, ln, 0.14, 0.14, "iron")
        for i in range(n_bay + 1):
            xb = x0 + i * dx
            box(xb, yy, (z_truss_bot + z_deck) * 0.5, 0.10, 0.10, z_deck - z_truss_bot, "iron")
            if i < n_bay:
                xn = xb + dx
                strut(xb, yy, z_truss_bot, xn, yy, z_deck - 0.08, 0.075, "iron")
                strut(xb, yy, z_deck - 0.08, xn, yy, z_truss_bot, 0.075, "iron")

    # Vertical glazed walls
    wh = z_eave - z_deck
    box(xc, y0 + 0.06, z_deck + wh * 0.5, ln, 0.10, wh, "glass")
    box(xc, y1 - 0.06, z_deck + wh * 0.5, ln, 0.10, wh, "glass")
    # Horizontal mid transom & gold eave trim
    for yy in (y0 + 0.02, y1 - 0.02):
        box(xc, yy, z_deck + wh * 0.48, ln, 0.14, 0.08, "iron")
        box(xc, yy, z_eave, ln, 0.18, 0.14, "gold")

    # Curved barrel-vault glass roof (r=1.80m above z_eave=9.55 -> crown z=11.35)
    n_arc = 10
    for i in range(n_arc):
        a = PI * (i + 0.5) / n_arc
        ly = hd * math.cos(a)
        lz = hd * math.sin(a)
        rx_a = math.degrees(a) - 90.0
        seg_w = (PI * hd / n_arc) * 1.08
        box(xc, yc + ly, z_eave + lz, ln, seg_w, 0.10, "glass", rx=rx_a)

    # Vertical & curved copper/iron portal ribs every bay
    for i in range(n_bay + 1):
        xb = x0 + i * dx
        box(xb, y0 + 0.02, z_deck + wh * 0.5, 0.12, 0.16, wh, "copper")
        box(xb, y1 - 0.02, z_deck + wh * 0.5, 0.12, 0.16, wh, "copper")
        for j in range(n_arc):
            a = PI * (j + 0.5) / n_arc
            ly = (hd + 0.04) * math.cos(a)
            lz = (hd + 0.04) * math.sin(a)
            rx_a = math.degrees(a) - 90.0
            seg_w = (PI * hd / n_arc) * 1.08
            box(xb, yc + ly, z_eave + lz, 0.12, seg_w, 0.14, "copper", rx=rx_a)

# ---------------------------------------------------------------------------
# 6. SPIRAL STAIR (center x=6.4, y=8.4, north side of glass bridge, near East Wing)
# ---------------------------------------------------------------------------

def build_spiral_stair():
    cx, cy = 6.4, 8.4
    r_outer = 2.20
    z_top = 6.80
    n_steps = 36
    turns = 1.45

    # Central iron column
    drum(cx, cy, z_top * 0.5 + 0.65, 0.24, 0.24, z_top + 1.30, 16, "iron")
    drum(cx, cy, 0.12, 0.42, 0.36, 0.24, 16, "stone")

    # Small iron support post under bridge deck adjacent to stair landing
    drum(cx - 0.4, 6.20, z_top * 0.5, 0.18, 0.18, z_top, 12, "iron")

    prev_hx = None
    prev_hy = None
    prev_hz = None
    for i in range(n_steps):
        t = i / (n_steps - 1)
        z = 0.22 + t * (z_top - 0.22)
        ang = (-15.0 + t * 360.0 * turns) * DEG
        deg = math.degrees(ang)
        # Wedge-like wood tread (overlapping wide slab from center pole to r_outer)
        tread_len = r_outer - 0.10
        tx = cx + (tread_len * 0.5) * math.cos(ang)
        ty = cy + (tread_len * 0.5) * math.sin(ang)
        box(tx, ty, z, tread_len, 0.72, 0.12, "wood", rz=deg)
        # Outer baluster post
        bx = cx + (r_outer - 0.08) * math.cos(ang)
        by = cy + (r_outer - 0.08) * math.sin(ang)
        box(bx, by, z + 0.52, 0.06, 0.06, 0.96, "iron")
        hz = z + 0.98
        if prev_hx is not None:
            strut(prev_hx, prev_hy, prev_hz, bx, by, hz, 0.075, "iron")
        prev_hx, prev_hy, prev_hz = bx, by, hz

    # Short landing connecting spiral stair top to glass bridge north door
    box(cx, 6.90, z_top, 1.85, 1.50, 0.22, "wood")
    box(cx - 0.90, 6.90, z_top + 0.50, 0.07, 1.50, 0.95, "iron")
    box(cx + 0.90, 6.90, z_top + 0.50, 0.07, 1.50, 0.95, "iron")

# ---------------------------------------------------------------------------
# Assemble Meridian Court
# ---------------------------------------------------------------------------

build_front_range()
# West wing (longer): x=-17..-9, y=-4..18
build_wing(-17.0, -9.0, -4.0, 18.0, 10.8, 14.8, is_west=True)
# East wing (shorter): x=9..17, y=-4..10
build_wing(9.0, 17.0, -4.0, 10.0, 10.8, 14.8, is_west=False)
build_clock_tower()
build_rotunda()
build_glass_bridge()
build_spiral_stair()

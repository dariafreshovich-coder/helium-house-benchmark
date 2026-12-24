# Meridian Court 3D reconstruction (court05)
# Only preloaded primitives (box, drum) and math/basic builtins used.

PI = math.pi
SQRT2 = math.sqrt(2.0)
DEG = PI / 180.0
RAD = 180.0 / PI

# ---------------------------------------------------------------------------
# Basic geometry helpers
# ---------------------------------------------------------------------------

def rbox(cx, cy, cz, lx, ly, lz, w, d, h, m, rz=0.0, rx=0.0, ry=0.0):
    """Place a box specified in local frame (lx, ly, lz) rotated around world Z by rz."""
    a = rz * DEG
    ca = math.cos(a)
    sa = math.sin(a)
    wx = cx + lx * ca - ly * sa
    wy = cy + lx * sa + ly * ca
    wz = cz + lz
    box(wx, wy, wz, w, d, h, m, rx, ry, rz)


def line_box(x0, y0, z0, x1, y1, z1, thick, depth, m):
    """Connect two 3D points with a rectangular bar (used for rakes, trusses, handrails)."""
    dx = x1 - x0
    dy = y1 - y0
    dz = z1 - z0
    length = math.sqrt(dx * dx + dy * dy + dz * dz)
    if length < 1e-5:
        return
    mx = 0.5 * (x0 + x1)
    my = 0.5 * (y0 + y1)
    mz = 0.5 * (z0 + z1)
    horiz = math.sqrt(dx * dx + dy * dy)
    if horiz < 1e-5:
        box(mx, my, mz, thick, depth, length, m)
        return
    yaw = math.atan2(dy, dx) * RAD
    pitch = math.atan2(dz, horiz) * RAD
    # Local +X along bar: rotation order X then Y then Z -> Ry(-pitch) then Rz(yaw)
    box(mx, my, mz, length, depth, thick, m, 0.0, -pitch, yaw)


def sq_prism(x, y, z0, z1, hw, hd, m):
    h = z1 - z0
    if h > 1e-5:
        box(x, y, 0.5 * (z0 + z1), 2.0 * hw, 2.0 * hd, h, m)


def frustum(x, y, z0, z1, r0, r1, n, m, phase=0.0):
    h = z1 - z0
    if h > 1e-5:
        drum(x, y, 0.5 * (z0 + z1), max(0.015, r0), max(0.015, r1), h, n, m, phase)


def square_frustum(x, y, z0, z1, hw0, hw1, m):
    frustum(x, y, z0, z1, hw0 * SQRT2, hw1 * SQRT2, 4, m, 45.0)


def oct_frustum(x, y, z0, z1, ap0, ap1, m):
    c = math.cos(22.5 * DEG)
    frustum(x, y, z0, z1, ap0 / c, ap1 / c, 8, m, 22.5)


def quoins(x, y, z0, z1, w_long=0.68, w_short=0.40, depth=0.38, course_h=0.48, sx=1, sy=1):
    """Alternating ivory corner quoins along a vertical corner at (x, y)."""
    # sx, sy in {-1, +1} point outward from the wall corner.
    z = z0
    idx = 0
    while z + 0.05 < z1:
        ch = min(course_h * 0.82, z1 - z)
        zc = z + 0.5 * ch
        if idx % 2 == 0:
            wx = w_long
            wy = w_short
        else:
            wx = w_short
            wy = w_long
        # X-facing block (projects along sx)
        box(x + sx * (0.5 * wx - 0.16), y - sy * (0.5 * depth - 0.10), zc,
            wx, depth, ch, 'ivory')
        # Y-facing block (projects along sy)
        box(x - sx * (0.5 * depth - 0.10), y + sy * (0.5 * wy - 0.16), zc,
            depth, wy, ch, 'ivory')
        z += course_h
        idx += 1


def draw_window(cx, cy, z0, w, h, rz=0.0, arched=True, panes_x=2, panes_y=3):
    """Detailed window facing local -Y, rotated by rz around world Z."""
    zc = z0 + 0.5 * h
    hw = 0.5 * w
    # Sill & brackets
    rbox(cx, cy, z0, 0.0, -0.14, 0.05, w + 0.42, 0.30, 0.16, 'ivory', rz)
    rbox(cx, cy, z0, -hw * 0.68, -0.12, -0.09, 0.16, 0.22, 0.14, 'stone', rz)
    rbox(cx, cy, z0, hw * 0.68, -0.12, -0.09, 0.16, 0.22, 0.14, 'stone', rz)

    if arched:
        r_arch = hw
        z_spring = z0 + h - r_arch
        h_rect = z_spring - z0
        # Rect glass lower section
        if h_rect > 0.05:
            rbox(cx, cy, z0 + 0.12, 0.0, -0.04, 0.5 * h_rect, w - 0.04, 0.08, h_rect + 0.04, 'glass', rz)
        # Semicircular glass upper fan
        n_fan = 8
        for i in range(n_fan):
            a0 = PI * i / n_fan
            a1 = PI * (i + 1) / n_fan
            am = 0.5 * (a0 + a1)
            seg_y = math.sin(am) * r_arch
            if seg_y > 0.04:
                seg_w = r_arch * (math.cos(a0) - math.cos(a1)) + 0.03
                seg_x = 0.5 * r_arch * (math.cos(a0) + math.cos(a1))
                rbox(cx, cy, z_spring, seg_x, -0.04, 0.5 * seg_y, seg_w, 0.08, seg_y + 0.02, 'glass', rz)
        # Side ivory jambs
        rbox(cx, cy, z0 + 0.12, -hw - 0.08, -0.09, 0.5 * h_rect, 0.18, 0.18, h_rect + 0.06, 'ivory', rz)
        rbox(cx, cy, z0 + 0.12, hw + 0.08, -0.09, 0.5 * h_rect, 0.18, 0.18, h_rect + 0.06, 'ivory', rz)
        # Arch surround segments (voussoirs)
        n_arch = 7
        r_out = r_arch + 0.10
        for i in range(n_arch):
            a = PI * (i + 0.5) / n_arch
            ax = math.cos(a) * r_out
            az = math.sin(a) * r_out
            # Tangent box along arch
            seg_len = PI * r_out / n_arch + 0.07
            ang_deg = a * RAD - 90.0
            a_r = rz * DEG
            wx = cx + ax * math.cos(a_r) + 0.11 * math.sin(a_r)
            wy = cy + ax * math.sin(a_r) - 0.11 * math.cos(a_r)
            wz = z_spring + az
            # Rotate around local Y (in wall plane), then around Z (face angle)
            box(wx, wy, wz, seg_len, 0.22, 0.21 if i != n_arch // 2 else 0.28, 'ivory', 0.0, -ang_deg, rz)
        # Transom at springing line
        rbox(cx, cy, z_spring, 0.0, -0.09, 0.0, w + 0.06, 0.12, 0.10, 'ivory', rz)
        # Mullions inside lower rect
        for p in range(1, panes_x):
            px = -hw + w * p / panes_x
            rbox(cx, cy, z0 + 0.12, px, -0.085, 0.5 * (h - 0.18), 0.075, 0.10, h - 0.18, 'ivory', rz)
        # Horizontal pane bars
        for q in range(1, panes_y):
            pz = z0 + 0.12 + h_rect * q / panes_y
            rbox(cx, cy, pz, 0.0, -0.085, 0.0, w - 0.02, 0.09, 0.065, 'ivory', rz)
    else:
        # Rectangular window
        rbox(cx, cy, zc, 0.0, -0.04, 0.0, w - 0.04, 0.08, h - 0.12, 'glass', rz)
        # Side ivory jambs
        rbox(cx, cy, zc, -hw - 0.08, -0.09, 0.0, 0.18, 0.18, h, 'ivory', rz)
        rbox(cx, cy, zc, hw + 0.08, -0.09, 0.0, 0.18, 0.18, h, 'ivory', rz)
        # Lintel + keystone
        rbox(cx, cy, z0 + h, 0.0, -0.12, 0.06, w + 0.42, 0.26, 0.24, 'ivory', rz)
        rbox(cx, cy, z0 + h, 0.0, -0.15, 0.12, 0.26, 0.26, 0.28, 'ivory', rz)
        # Mullions & bars
        for p in range(1, panes_x):
            px = -hw + w * p / panes_x
            rbox(cx, cy, zc, px, -0.085, 0.0, 0.075, 0.10, h - 0.10, 'ivory', rz)
        for q in range(1, panes_y):
            pz = z0 + 0.12 + (h - 0.20) * q / panes_y
            rbox(cx, cy, pz, 0.0, -0.085, 0.0, w - 0.02, 0.09, 0.065, 'ivory', rz)


def draw_balcony(x0, x1, y_wall, z_floor, outward_dir=-1, depth=1.05):
    """Ivory cantilevered balcony slab with corbels and dark iron picket railing.
    outward_dir: -1 for facing -Y, +1 for facing +Y.
    """
    w = x1 - x0
    xc = 0.5 * (x0 + x1)
    yc = y_wall + outward_dir * 0.5 * depth
    yf = y_wall + outward_dir * depth
    # Slab
    box(xc, yc, z_floor - 0.08, w + 0.16, depth + 0.08, 0.24, 'ivory')
    box(xc, yc, z_floor - 0.24, w + 0.04, depth - 0.04, 0.12, 'stone')
    # Corbels
    n_corb = max(3, int(round(w / 1.35)) + 1)
    for i in range(n_corb):
        cx = x0 + 0.25 + (w - 0.50) * i / max(1, n_corb - 1)
        box(cx, y_wall + outward_dir * 0.40, z_floor - 0.42, 0.22, depth * 0.72, 0.28, 'ivory')
        box(cx, y_wall + outward_dir * 0.22, z_floor - 0.62, 0.18, depth * 0.36, 0.20, 'stone')
    # Iron railing (front + 2 sides)
    rh = 1.02
    box(xc, yf - outward_dir * 0.06, z_floor + rh, w + 0.10, 0.08, 0.07, 'iron')
    box(xc, yf - outward_dir * 0.06, z_floor + 0.14, w + 0.08, 0.06, 0.05, 'iron')
    box(x0 + 0.03, yc, z_floor + rh, 0.08, depth, 0.07, 'iron')
    box(x1 - 0.03, yc, z_floor + rh, 0.08, depth, 0.07, 'iron')
    # Corner posts
    box(x0 + 0.03, yf - outward_dir * 0.06, z_floor + 0.54, 0.12, 0.12, rh + 0.10, 'iron')
    box(x1 - 0.03, yf - outward_dir * 0.06, z_floor + 0.54, 0.12, 0.12, rh + 0.10, 'iron')
    # Front pickets
    n_pick = max(6, int(round(w / 0.24)))
    for i in range(1, n_pick):
        px = x0 + w * i / n_pick
        box(px, yf - outward_dir * 0.06, z_floor + 0.52, 0.045, 0.045, rh - 0.06, 'iron')
    # Side pickets
    for side_x in (x0 + 0.03, x1 - 0.03):
        for j in range(1, 4):
            py = y_wall + outward_dir * depth * j / 4.0
            box(side_x, py, z_floor + 0.52, 0.045, 0.045, rh - 0.06, 'iron')


def draw_balcony_x(y0, y1, x_wall, z_floor, outward_dir=1, depth=0.95):
    """Ivory cantilevered balcony along an X-facing wall (courtyard side of West Wing)."""
    d = y1 - y0
    yc = 0.5 * (y0 + y1)
    xc = x_wall + outward_dir * 0.5 * depth
    xf = x_wall + outward_dir * depth
    box(xc, yc, z_floor - 0.08, depth + 0.08, d + 0.16, 0.24, 'ivory')
    box(xc, yc, z_floor - 0.24, depth - 0.04, d + 0.04, 0.12, 'stone')
    n_corb = max(3, int(round(d / 1.55)) + 1)
    for i in range(n_corb):
        cy = y0 + 0.30 + (d - 0.60) * i / max(1, n_corb - 1)
        box(x_wall + outward_dir * 0.38, cy, z_floor - 0.42, depth * 0.72, 0.22, 0.28, 'ivory')
    rh = 1.00
    box(xf - outward_dir * 0.06, yc, z_floor + rh, 0.08, d + 0.10, 0.07, 'iron')
    box(xf - outward_dir * 0.06, yc, z_floor + 0.14, 0.06, d + 0.08, 0.05, 'iron')
    box(xc, y0 + 0.03, z_floor + rh, depth, 0.08, 0.07, 'iron')
    box(xc, y1 - 0.03, z_floor + rh, depth, 0.08, 0.07, 'iron')
    box(xf - outward_dir * 0.06, y0 + 0.03, z_floor + 0.54, 0.12, 0.12, rh + 0.10, 'iron')
    box(xf - outward_dir * 0.06, y1 - 0.03, z_floor + 0.54, 0.12, 0.12, rh + 0.10, 'iron')
    n_pick = max(6, int(round(d / 0.28)))
    for i in range(1, n_pick):
        py = y0 + d * i / n_pick
        box(xf - outward_dir * 0.06, py, z_floor + 0.52, 0.045, 0.045, rh - 0.06, 'iron')


def draw_gable_x(x_face, y_center, half_span, z_eave, z_ridge, thick=0.45, rake_out=0.58):
    """Brick gable triangle on an X-facing wall (facing +/-X) with copper rake trim."""
    n_steps = 14
    rise = z_ridge - z_eave
    sh = rise / n_steps
    for i in range(n_steps):
        t = (i + 0.5) / n_steps
        w = 2.0 * half_span * (1.0 - t)
        if w > 0.10:
            box(x_face, y_center, z_eave + (i + 0.5) * sh, thick, w, sh + 0.04, 'brick')
    # Copper rake trim along both slopes
    xr = x_face + (0.06 if x_face > 0 else -0.06)
    line_box(xr, y_center - half_span - rake_out, z_eave - 0.22,
             xr, y_center, z_ridge + 0.14, 0.26, 0.34, 'copper')
    line_box(xr, y_center + half_span + rake_out, z_eave - 0.22,
             xr, y_center, z_ridge + 0.14, 0.26, 0.34, 'copper')


def draw_gable_y(y_face, x_center, half_span, z_eave, z_ridge, thick=0.45, rake_out=0.58):
    """Brick gable triangle on a Y-facing wall (facing +/-Y) with copper rake trim."""
    n_steps = 14
    rise = z_ridge - z_eave
    sh = rise / n_steps
    for i in range(n_steps):
        t = (i + 0.5) / n_steps
        w = 2.0 * half_span * (1.0 - t)
        if w > 0.10:
            box(x_center, y_face, z_eave + (i + 0.5) * sh, w, thick, sh + 0.04, 'brick')
    yr = y_face + (0.06 if y_face > 0 else -0.06)
    line_box(x_center - half_span - rake_out, yr, z_eave - 0.22,
             x_center, yr, z_ridge + 0.14, 0.26, 0.34, 'copper')
    line_box(x_center + half_span + rake_out, yr, z_eave - 0.22,
             x_center, yr, z_ridge + 0.14, 0.26, 0.34, 'copper')


def draw_chimney(cx, cy, z_base, z_top, w=1.18, d=1.18):
    """Brick chimney stack with ivory cornice cap and clay/stone top."""
    sq_prism(cx, cy, z_base, z_top - 0.42, 0.5 * w, 0.5 * d, 'brick')
    box(cx, cy, z_top - 0.34, w + 0.18, d + 0.18, 0.16, 'ivory')
    box(cx, cy, z_top - 0.16, w + 0.28, d + 0.28, 0.22, 'ivory')
    # Subtle recessed flue opening
    box(cx, cy, z_top - 0.03, w - 0.22, d - 0.22, 0.08, 'slate')


# ---------------------------------------------------------------------------
# 1. MAIN FRONT RANGE (outer walls: x = -17..17, y = -12..-4)
# ---------------------------------------------------------------------------

def build_front_range():
    z_plinth = 0.90
    z_f1 = 4.90
    z_f2 = 9.00
    z_f3 = 13.00
    z_eave = 13.25
    z_ridge = 17.10

    # Three through-arches in ground floor (clear open from y=-12 to y=-4, Z=0..arch)
    arch_centers = [-5.5, -0.5, 4.5]
    arch_r = 2.00
    z_spring = 2.70

    # Solid ground-floor wall piers between and outside the arches
    piers = [
        (-17.0, -7.50),
        (-3.50, -2.50),
        (1.50, 2.50),
        (6.50, 17.0),
    ]
    for x0, x1 in piers:
        xc = 0.5 * (x0 + x1)
        w = x1 - x0
        box(xc, -8.0, 0.5 * z_f1, w, 8.0, z_f1, 'brick')
        # Stone plinth around solid exterior ends (skip arcade jamb inner corners)
        if x0 < -16.0:
            box(xc, -8.0, 0.5 * z_plinth, w + 0.14, 8.18, z_plinth, 'stone')
        elif x1 > 16.0:
            box(xc, -8.0, 0.5 * z_plinth, w + 0.14, 8.18, z_plinth, 'stone')
        else:
            # Slim arcade piers with stone bases & ivory quoins
            box(xc, -8.0, 0.25, w + 0.16, 8.20, 0.50, 'stone')
            quoins(x0, -12.0, 0.50, z_spring, 0.42, 0.30, 0.28, 0.46, sx=1, sy=-1)
            quoins(x1, -12.0, 0.50, z_spring, 0.42, 0.30, 0.28, 0.46, sx=-1, sy=-1)
            quoins(x0, -4.0, 0.50, z_spring, 0.42, 0.30, 0.28, 0.46, sx=1, sy=1)
            quoins(x1, -4.0, 0.50, z_spring, 0.42, 0.30, 0.28, 0.46, sx=-1, sy=1)

    # Extra stone base trim on west (-17..-7.5) front edge & east (6.5..17) front/rear
    box(-7.50 - 0.30, -8.0, 0.25, 0.72, 8.20, 0.50, 'stone')
    box(6.50 + 0.30, -8.0, 0.25, 0.72, 8.20, 0.50, 'stone')

    # Vaulted arch spandrels + archivolts + iron tie-bar X-bracing
    n_spandrel = 20
    for cx in arch_centers:
        # Solid brick spandrel fill above arch opening (exact curve, full 8m depth)
        for i in range(n_spandrel):
            x_a = cx - arch_r + (2.0 * arch_r) * i / n_spandrel
            x_b = cx - arch_r + (2.0 * arch_r) * (i + 1) / n_spandrel
            xm = 0.5 * (x_a + x_b)
            dx = xm - cx
            z_curve = z_spring + math.sqrt(max(0.0, arch_r * arch_r - dx * dx))
            h_fill = z_f1 - z_curve
            if h_fill > 0.03:
                box(xm, -8.0, z_curve + 0.5 * h_fill, (x_b - x_a) + 0.025, 8.0, h_fill, 'brick')
        # Front (-12) and Rear (-4) stone/ivory archivolts + iron imposts
        n_v = 13
        r_v = arch_r + 0.14
        for y_face, sy in ((-12.0, -1), (-4.0, 1)):
            # Impost blocks at springing
            box(cx - arch_r - 0.12, y_face + sy * 0.08, z_spring, 0.42, 0.30, 0.22, 'ivory')
            box(cx + arch_r + 0.12, y_face + sy * 0.08, z_spring, 0.42, 0.30, 0.22, 'ivory')
            for i in range(n_v):
                a = PI * (i + 0.5) / n_v
                vx = cx + math.cos(a) * r_v
                vz = z_spring + math.sin(a) * r_v
                seg_len = PI * r_v / n_v + 0.07
                ang_deg = a * RAD - 90.0
                box(vx, y_face + sy * 0.10, vz, seg_len, 0.24, 0.28 if i != n_v // 2 else 0.38,
                    'ivory', 0.0, -ang_deg, 0.0)
            # Slender iron tie-bar + X-bracing across arch crown (matches front view!)
            y_ir = y_face - sy * 0.22
            z_bar = z_spring + 1.05
            half_chord = math.sqrt(max(0.05, arch_r * arch_r - 1.05 * 1.05))
            box(cx, y_ir, z_bar, 2.0 * half_chord, 0.06, 0.06, 'iron')
            # Diagonal criss-cross bracing to crown
            for sgn in (-1.0, 1.0):
                line_box(cx + sgn * half_chord, y_ir, z_bar,
                         cx, y_ir, z_spring + arch_r - 0.06, 0.05, 0.05, 'iron')
                line_box(cx + sgn * (half_chord * 0.55), y_ir, z_bar,
                         cx - sgn * (half_chord * 0.15), y_ir, z_spring + arch_r - 0.18, 0.045, 0.045, 'iron')

    # Upper main body (Floors 2 & 3: solid x=-17..17, y=-12..-4, Z=4.9..13.0)
    sq_prism(0.0, -8.0, z_f1, z_f3, 17.0, 4.0, 'brick')

    # Horizontal ivory belt courses & main eave cornice
    box(0.0, -8.0, z_f1 + 0.14, 34.34, 8.34, 0.30, 'ivory')
    box(0.0, -8.0, z_f2 + 0.12, 34.28, 8.28, 0.26, 'ivory')
    box(0.0, -8.0, z_f3 + 0.12, 34.50, 8.50, 0.30, 'ivory')
    box(0.0, -8.0, z_f3 + 0.30, 34.72, 8.72, 0.16, 'stone')

    # Corner quoins on front range west & east exposed corners
    quoins(-17.0, -12.0, z_plinth, z_f3, 0.62, 0.38, 0.32, 0.48, sx=-1, sy=-1)
    quoins(17.0, -12.0, z_plinth, z_f3, 0.62, 0.38, 0.32, 0.48, sx=1, sy=-1)

    # Brick gables at both ends of front range (x=-17 and x=+17)
    draw_gable_x(-16.78, -8.0, 4.0, z_f3, z_ridge, 0.44, 0.56)
    draw_gable_x(16.78, -8.0, 4.0, z_f3, z_ridge, 0.44, 0.56)

    # Windows on Front (-Y = -12) and Rear (+Y = -4) courtyard faces
    win_xs = [-7.0, -4.2, -1.4, 1.4, 4.2, 7.0]
    for wx in win_xs:
        # Front face (-Y)
        draw_window(wx, -12.0, z_f1 + 0.32, 1.38, 3.05, rz=0.0, arched=True, panes_x=2, panes_y=3)
        draw_window(wx, -12.0, z_f2 + 0.32, 1.38, 2.75, rz=0.0, arched=False, panes_x=2, panes_y=3)
        # Rear courtyard face (+Y)
        draw_window(wx, -4.0, z_f1 + 0.32, 1.38, 3.05, rz=180.0, arched=True, panes_x=2, panes_y=3)
        draw_window(wx, -4.0, z_f2 + 0.32, 1.38, 2.75, rz=180.0, arched=False, panes_x=2, panes_y=3)

    # Front Range far-west narrow bay (left of clock tower, x = -16.1)
    draw_window(-16.05, -12.0, z_plinth + 0.25, 1.05, 3.00, rz=0.0, arched=True, panes_x=1, panes_y=3)
    draw_window(-16.05, -12.0, z_f1 + 0.32, 1.05, 2.95, rz=0.0, arched=True, panes_x=1, panes_y=3)
    draw_window(-16.05, -12.0, z_f2 + 0.32, 1.05, 2.70, rz=0.0, arched=False, panes_x=1, panes_y=3)

    # Front Range west end wall (x = -17.0, y = -12..-4)
    for wy in (-9.8, -6.2):
        draw_window(-17.0, wy, z_plinth + 0.25, 1.35, 3.00, rz=-90.0, arched=True, panes_x=2, panes_y=3)
        draw_window(-17.0, wy, z_f1 + 0.32, 1.35, 2.95, rz=-90.0, arched=False, panes_x=2, panes_y=3)
        draw_window(-17.0, wy, z_f2 + 0.32, 1.35, 2.70, rz=-90.0, arched=False, panes_x=2, panes_y=3)

    # Front Range east end wall (x = +17.0, visible above 2-story East Wing)
    for wy in (-9.8, -6.2):
        draw_window(17.0, wy, z_f2 + 0.32, 1.35, 2.70, rz=90.0, arched=False, panes_x=2, panes_y=3)

    # Two cantilevered balconies on Floor 2 front (-Y), flanking Arch 2
    draw_balcony(-8.30, -3.40, -12.0, z_f1 + 0.28, outward_dir=-1, depth=1.08)
    draw_balcony(1.70, 6.60, -12.0, z_f1 + 0.28, outward_dir=-1, depth=1.08)

    # Main East-West pitched slate roof (ridge at y=-8.0, Z=17.10; eaves Z=13.25)
    run_y = 4.55
    rise_z = z_ridge - z_eave
    slope_len = math.sqrt(run_y * run_y + rise_z * rise_z)
    slope_deg = math.atan2(rise_z, run_y) * RAD
    roof_w = 34.90
    # Front slope (-Y side, rises toward +Y -> rx = +slope_deg)
    box(0.0, -8.0 - 0.5 * run_y, 0.5 * (z_eave + z_ridge), roof_w, slope_len, 0.22, 'slate', slope_deg, 0.0, 0.0)
    # Rear slope (+Y side, falls toward +Y -> rx = -slope_deg)
    box(0.0, -8.0 + 0.5 * run_y, 0.5 * (z_eave + z_ridge), roof_w, slope_len, 0.22, 'slate', -slope_deg, 0.0, 0.0)
    # Standing-seam ribs along slate slopes (skip valley inside West Wing on rear slope)
    n_ribs = 44
    for i in range(n_ribs + 1):
        rx_pos = -17.2 + 34.4 * i / n_ribs
        # Front slope ribs
        box(rx_pos, -8.0 - 0.5 * run_y, 0.5 * (z_eave + z_ridge) + 0.14,
            0.09, slope_len, 0.10, 'slate', slope_deg, 0.0, 0.0)
        # Rear slope ribs (clip against West Wing valley line |x+13| = y+8)
        if abs(rx_pos + 13.0) < 4.55:
            y_start = -8.0 + abs(rx_pos + 13.0)
            y_end = -8.0 + run_y
            seg_y = y_end - y_start
            if seg_y > 0.25:
                seg_l = seg_y * slope_len / run_y
                ym = 0.5 * (y_start + y_end)
                zm = z_ridge - (ym + 8.0) * rise_z / run_y + 0.14
                box(rx_pos, ym, zm, 0.09, seg_l, 0.10, 'slate', -slope_deg, 0.0, 0.0)
        else:
            box(rx_pos, -8.0 + 0.5 * run_y, 0.5 * (z_eave + z_ridge) + 0.14,
                0.09, slope_len, 0.10, 'slate', -slope_deg, 0.0, 0.0)

    # Copper ridge cap & eave trim strips
    box(0.0, -8.0, z_ridge + 0.18, roof_w + 0.16, 0.42, 0.28, 'copper')
    box(0.0, -8.0 - run_y, z_eave - 0.02, roof_w + 0.12, 0.26, 0.20, 'copper')
    box(0.0, -8.0 + run_y, z_eave - 0.02, roof_w + 0.12, 0.26, 0.20, 'copper')

    # 3 Front Dormers (copper roofs, brick cheeks, ivory gables & 2x2 windows)
    for dx in (-6.5, -1.2, 4.1):
        d_y0 = -12.18
        d_y1 = -8.85
        d_yc = 0.5 * (d_y0 + d_y1)
        d_len = d_y1 - d_y0
        d_w = 2.15
        z_db = 13.30
        z_de = 15.25
        z_dr = 16.30
        # Dormer body
        box(dx, d_yc, 0.5 * (z_db + z_de), d_w, d_len, z_de - z_db, 'brick')
        # Front face ivory trim frame
        box(dx, d_y0, 0.5 * (z_db + z_de), d_w + 0.12, 0.18, z_de - z_db + 0.06, 'ivory')
        # Front gable triangle in ivory
        draw_gable_y(d_y0, dx, 0.5 * d_w, z_de, z_dr, 0.20, 0.22)
        # Dormer window (2x2 glass panes)
        box(dx, d_y0 - 0.10, 0.5 * (z_db + z_de) + 0.08, 1.32, 0.08, 1.32, 'glass')
        box(dx, d_y0 - 0.14, 0.5 * (z_db + z_de) + 0.08, 0.09, 0.10, 1.34, 'ivory')
        box(dx, d_y0 - 0.14, 0.5 * (z_db + z_de) + 0.08, 1.34, 0.10, 0.09, 'ivory')
        box(dx, d_y0 - 0.16, z_db + 0.28, 1.56, 0.20, 0.14, 'ivory')
        # Pitched copper roof over dormer
        dr_hw = 0.5 * d_w + 0.26
        dr_rise = z_dr - z_de + 0.12
        dr_len = math.sqrt(dr_hw * dr_hw + dr_rise * dr_rise)
        dr_ang = math.atan2(dr_rise, dr_hw) * RAD
        box(dx - 0.5 * dr_hw, d_yc - 0.10, 0.5 * (z_de + z_dr), dr_len, d_len + 0.42, 0.16, 'copper', 0.0, -dr_ang, 0.0)
        box(dx + 0.5 * dr_hw, d_yc - 0.10, 0.5 * (z_de + z_dr), dr_len, d_len + 0.42, 0.16, 'copper', 0.0, dr_ang, 0.0)
        box(dx, d_yc - 0.10, z_dr + 0.10, 0.20, d_len + 0.44, 0.18, 'copper')


# ---------------------------------------------------------------------------
# 2. CLOCK TOWER (West front corner, max Z = 33.84 exact)
# ---------------------------------------------------------------------------

def build_clock_tower():
    cx = -11.9
    cy = -11.9
    hw = 3.30  # 6.6 x 6.6 m shaft: x=-15.2..-8.6, y=-15.2..-8.6

    z_plinth = 0.90
    z_f1 = 4.90
    z_f2 = 9.00
    z_f3 = 13.00
    z_f4 = 17.05
    z_clk_top = 21.50
    z_belfry_floor = 21.85
    z_belfry_top = 24.45

    # Stone plinth & brick shaft
    sq_prism(cx, cy, 0.0, z_plinth, hw + 0.18, hw + 0.18, 'stone')
    sq_prism(cx, cy, z_plinth, z_clk_top, hw, hw, 'brick')

    # Alternating ivory corner quoins on all 4 vertical corners
    for sx in (-1, 1):
        for sy in (-1, 1):
            quoins(cx + sx * hw, cy + sy * hw, z_plinth, z_clk_top - 0.15,
                   0.68, 0.42, 0.36, 0.48, sx=sx, sy=sy)

    # Ivory horizontal belt courses
    for zb, bh, pad in ((z_f1, 0.30, 0.22), (z_f2, 0.28, 0.20),
                        (z_f3, 0.30, 0.22), (z_f4, 0.32, 0.24)):
        box(cx, cy, zb + 0.5 * bh, 2.0 * (hw + pad), 2.0 * (hw + pad), bh, 'ivory')

    # Tower windows (Floors 1-4)
    fl_ranges = (
        (z_plinth + 0.28, 3.15),
        (z_f1 + 0.36, 3.10),
        (z_f2 + 0.36, 3.05),
        (z_f3 + 0.36, 3.05),
    )
    for z0, wh in fl_ranges:
        # Front (-Y): 2 arched windows
        draw_window(cx - 1.48, cy - hw, z0, 1.38, wh, rz=0.0, arched=True, panes_x=2, panes_y=3)
        draw_window(cx + 1.48, cy - hw, z0, 1.38, wh, rz=0.0, arched=True, panes_x=2, panes_y=3)
        # Projecting side faces (-X and +X): 1 arched window centered at y = -13.6
        draw_window(cx - hw, -13.60, z0, 1.38, wh, rz=-90.0, arched=True, panes_x=2, panes_y=3)
        draw_window(cx + hw, -13.60, z0, 1.38, wh, rz=90.0, arched=True, panes_x=2, panes_y=3)
    # On Floor 4 (above front range), add 2nd window on north face
    draw_window(cx - 1.48, cy + hw, z_f3 + 0.36, 1.38, 2.65, rz=180.0, arched=True, panes_x=2, panes_y=3)
    draw_window(cx + 1.48, cy + hw, z_f3 + 0.36, 1.38, 2.65, rz=180.0, arched=True, panes_x=2, panes_y=3)

    # Gold frieze band near top of clock stage
    box(cx, cy, z_clk_top - 0.34, 2.0 * hw + 0.14, 2.0 * hw + 0.14, 0.44, 'gold')
    box(cx, cy, z_clk_top - 0.60, 2.0 * hw + 0.24, 2.0 * hw + 0.24, 0.14, 'ivory')

    # Four detailed circular clock faces (centered at Z = 19.40)
    z_dial = 19.40
    r_dial = 1.66
    for rz in (0.0, 90.0, 180.0, -90.0):
        a_r = rz * DEG
        nx = math.sin(a_r)
        ny = -math.cos(a_r)
        fx = cx + nx * (hw + 0.04)
        fy = cy + ny * (hw + 0.04)
        # Build flat circular bezel & dial via radial ring of segments (drum is vertical only!)
        n_seg = 24
        for i in range(n_seg):
            ang = 2.0 * PI * i / n_seg
            ang_d = ang * RAD
            # Gold outer bezel ring
            r_bez = r_dial + 0.12
            bx_l = math.cos(ang) * r_bez
            bz_l = math.sin(ang) * r_bez
            seg_len = 2.0 * PI * r_bez / n_seg + 0.08
            rbox(fx, fy, z_dial, bx_l, -0.06, bz_l, 0.20, 0.14, seg_len, 'gold', rz, 0.0, -ang_d)
        # Dark slate clock dial disc (vertical radial wedges)
        n_pie = 16
        for i in range(n_pie):
            ang = PI * i / n_pie
            ang_d = ang * RAD
            rbox(fx, fy, z_dial, 0.0, -0.03, 0.0, 2.0 * r_dial, 0.07, r_dial * 0.44, 'slate', rz, 0.0, -ang_d)
        # 12 gold hour tick marks
        for h_i in range(12):
            ang = 2.0 * PI * h_i / 12.0
            ang_d = ang * RAD
            tx = math.cos(ang) * (r_dial - 0.24)
            tz = math.sin(ang) * (r_dial - 0.24)
            tlen = 0.34 if h_i % 3 == 0 else 0.22
            twid = 0.09 if h_i % 3 == 0 else 0.06
            rbox(fx, fy, z_dial, tx, -0.085, tz, tlen, 0.06, twid, 'gold', rz, 0.0, -ang_d)
        # Center gold hub
        rbox(fx, fy, z_dial, 0.0, -0.10, 0.0, 0.26, 0.10, 0.26, 'gold', rz)
        # Clock hands (~10:10 position): hour hand up-left (150 deg), minute hand up-right (30 deg)
        for hand_deg, h_len, h_w, h_mat in ((148.0, 1.05, 0.12, 'gold'),
                                            (28.0, 1.44, 0.085, 'gold'),
                                            (228.0, 0.65, 0.055, 'copper')):
            ha = hand_deg * DEG
            hx = 0.5 * h_len * math.cos(ha)
            hz = 0.5 * h_len * math.sin(ha)
            rbox(fx, fy, z_dial, hx, -0.115, hz, h_len, 0.06, h_w, h_mat, rz, 0.0, -hand_deg)

    # Belfry projecting balcony slab
    sq_prism(cx, cy, z_clk_top, z_belfry_floor, hw + 0.36, hw + 0.36, 'stone')
    box(cx, cy, z_clk_top + 0.12, 2.0 * hw + 0.88, 2.0 * hw + 0.88, 0.20, 'ivory')

    # Belfry iron balustrade wrapping all 4 edges
    rail_hw = hw + 0.18
    rail_h = 0.96
    for rz in (0.0, 90.0, 180.0, -90.0):
        rbox(cx, cy, z_belfry_floor, 0.0, -rail_hw, rail_h, 2.0 * rail_hw + 0.08, 0.08, 0.08, 'iron', rz)
        rbox(cx, cy, z_belfry_floor, 0.0, -rail_hw, 0.14, 2.0 * rail_hw + 0.08, 0.06, 0.06, 'iron', rz)
        n_pk = 18
        for i in range(n_pk + 1):
            px = -rail_hw + 2.0 * rail_hw * i / n_pk
            rbox(cx, cy, z_belfry_floor, px, -rail_hw, 0.5 * rail_h, 0.048, 0.048, rail_h, 'iron', rz)

    # Open belfry corner piers & 4 open arches (clear sky view through belfry!)
    pier_hw = 0.42
    pier_off = hw - 0.55
    for sx in (-1, 1):
        for sy in (-1, 1):
            px = cx + sx * pier_off
            py = cy + sy * pier_off
            sq_prism(px, py, z_belfry_floor, z_belfry_top - 0.10, pier_hw, pier_hw, 'ivory')
            box(px, py, z_belfry_floor + 0.20, 2.0 * pier_hw + 0.14, 2.0 * pier_hw + 0.14, 0.28, 'stone')
            box(px, py, z_belfry_top - 0.85, 2.0 * pier_hw + 0.12, 2.0 * pier_hw + 0.12, 0.18, 'stone')
    # Top frieze connecting the 4 belfry piers
    arch_span = 2.0 * (pier_off - pier_hw)
    r_barch = 0.5 * arch_span
    z_bspring = z_belfry_top - 0.80 - 0.45 * r_barch
    for rz in (0.0, 90.0, 180.0, -90.0):
        # Upper flat beam above arch crown
        rbox(cx, cy, z_belfry_top - 0.20, 0.0, -pier_off, 0.0, 2.0 * pier_off + 0.78, 0.62, 0.40, 'ivory', rz)
        # Curved arch spandrel segments (elliptical gentle arch matching view)
        n_ba = 11
        for i in range(n_ba):
            a = PI * (i + 0.5) / n_ba
            ax = math.cos(a) * r_barch
            az = math.sin(a) * (0.58 * r_barch)
            z_cur = z_bspring + az
            h_sp = (z_belfry_top - 0.36) - z_cur
            if h_sp > 0.04:
                seg_w = (arch_span / n_ba) + 0.14
                rbox(cx, cy, z_cur, ax, -pier_off, 0.5 * h_sp, seg_w, 0.56, h_sp, 'ivory', rz)

    # Hanging Gold Bell inside open belfry
    box(cx, cy, z_belfry_top - 0.32, 2.0 * pier_off, 0.26, 0.26, 'wood')
    frustum(cx, cy, z_belfry_top - 0.82, z_belfry_top - 0.35, 0.18, 0.18, 12, 'iron')
    bell_profile = (
        (22.35, 22.58, 1.18, 0.96),
        (22.58, 22.90, 0.96, 0.78),
        (22.90, 23.30, 0.78, 0.66),
        (23.30, 23.62, 0.66, 0.44),
        (23.62, 23.80, 0.44, 0.18),
    )
    for zb0, zb1, rb0, rb1 in bell_profile:
        frustum(cx, cy, zb0, zb1, rb0, rb1, 20, 'gold')
    frustum(cx, cy, 22.14, 22.40, 0.16, 0.10, 12, 'iron')

    # Upper belfry eave slab (dark slate overhang)
    sq_prism(cx, cy, z_belfry_top - 0.05, z_belfry_top + 0.24, hw + 0.58, hw + 0.58, 'slate')
    box(cx, cy, z_belfry_top + 0.22, 2.0 * (hw + 0.68), 2.0 * (hw + 0.68), 0.14, 'copper')

    # Square flared bell-cast copper roof (Z = 24.69 .. 26.25)
    sq_roof_pts = [
        (24.69, 3.85),
        (24.92, 3.40),
        (25.20, 2.98),
        (25.55, 2.60),
        (25.92, 2.28),
        (26.25, 2.02),
    ]
    for i in range(len(sq_roof_pts) - 1):
        z0, hw0 = sq_roof_pts[i]
        z1, hw1 = sq_roof_pts[i + 1]
        square_frustum(cx, cy, z0, z1, hw0, hw1, 'copper')

    # Slate collar band + Octagonal ivory drum + Slate cornice ring
    oct_frustum(cx, cy, 26.25, 26.46, 2.06, 2.06, 'slate')
    oct_frustum(cx, cy, 26.46, 27.62, 1.88, 1.88, 'ivory')
    oct_frustum(cx, cy, 27.62, 27.88, 2.12, 2.16, 'slate')

    # Octagonal copper spire (flared base then crisp steep taper, Z = 27.88 .. 31.85)
    spire_pts = [
        (27.88, 2.08),
        (28.18, 1.72),
        (28.52, 1.44),
        (29.20, 1.12),
        (30.10, 0.72),
        (31.05, 0.34),
        (31.85, 0.13),
    ]
    for i in range(len(spire_pts) - 1):
        z0, ap0 = spire_pts[i]
        z1, ap1 = spire_pts[i + 1]
        oct_frustum(cx, cy, z0, z1, ap0, ap1, 'copper')

    # Gold orb / finial collar (Z = 31.85 .. 32.25)
    frustum(cx, cy, 31.85, 32.02, 0.24, 0.28, 16, 'gold')
    frustum(cx, cy, 32.02, 32.26, 0.28, 0.10, 16, 'gold')

    # Flagpole (top EXACTLY Z = 33.84!)
    frustum(cx, cy, 32.20, 33.76, 0.055, 0.042, 12, 'iron')
    frustum(cx, cy, 33.76, 33.84, 0.075, 0.030, 12, 'gold')  # Top Z = 33.840 exact

    # Red flag pointing straight +X near top of flagpole
    box(cx + 0.80, cy, 33.24, 1.54, 0.06, 0.62, 'red')
    box(cx + 0.04, cy, 33.24, 0.08, 0.09, 0.68, 'gold')


# ---------------------------------------------------------------------------
# 3. ROTUNDA (East front corner, domed 3-story cylinder)
# ---------------------------------------------------------------------------

def build_rotunda():
    cx = 12.6
    cy = -12.0
    r = 4.20

    z_plinth = 0.90
    z_f1 = 4.90
    z_f2 = 9.00
    z_f3 = 13.00
    z_eave = 13.60

    # Stone plinth & brick drum body
    frustum(cx, cy, 0.0, z_plinth, r + 0.16, r + 0.16, 32, 'stone')
    frustum(cx, cy, z_plinth, z_f3, r, r, 32, 'brick')

    # Ivory horizontal belt rings & eave cornice
    frustum(cx, cy, z_f1, z_f1 + 0.30, r + 0.18, r + 0.18, 32, 'ivory')
    frustum(cx, cy, z_f2, z_f2 + 0.28, r + 0.18, r + 0.18, 32, 'ivory')
    frustum(cx, cy, z_f3, z_f3 + 0.32, r + 0.28, r + 0.32, 32, 'ivory')
    frustum(cx, cy, z_f3 + 0.32, z_eave, r + 0.44, r + 0.48, 32, 'slate')
    frustum(cx, cy, z_eave - 0.10, z_eave + 0.06, r + 0.50, r + 0.48, 32, 'copper')

    # Arched windows wrapping around exposed arc (-167 deg through -90 deg to +13 deg)
    # 14-bay full circle spacing (25.714 deg per bay) -> 8 exposed bays!
    step = 360.0 / 14.0
    win_angles = [-90.0 + step * k for k in range(-3, 5)]
    fl_ranges = (
        (z_plinth + 0.28, 3.15),
        (z_f1 + 0.36, 3.05),
        (z_f2 + 0.36, 2.95),
    )
    for ang_d in win_angles:
        ang_r = ang_d * DEG
        wx = cx + math.cos(ang_r) * r
        wy = cy + math.sin(ang_r) * r
        rz = ang_d + 90.0
        for z0, wh in fl_ranges:
            draw_window(wx, wy, z0, 1.32, wh, rz=rz, arched=True, panes_x=2, panes_y=3)

    # Copper Dome (smooth multi-ring elliptical hemisphere, Z = 13.60 .. 17.90)
    r_dome = r + 0.40
    h_dome = 4.30
    n_rings = 12
    for i in range(n_rings):
        t0 = 0.5 * PI * i / n_rings
        t1 = 0.5 * PI * (i + 1) / n_rings
        z0 = z_eave + h_dome * math.sin(t0)
        z1 = z_eave + h_dome * math.sin(t1)
        r0 = r_dome * math.cos(t0)
        r1 = r_dome * math.cos(t1)
        frustum(cx, cy, z0, z1, r0, r1, 32, 'copper')

    # Subtle radial standing seams on dome (16 ribs)
    n_seams = 16
    for s in range(n_seams):
        ang_d = 360.0 * s / n_seams
        ang_r = ang_d * DEG
        ca = math.cos(ang_r)
        sa = math.sin(ang_r)
        for i in range(6):
            t0 = 0.5 * PI * i / 6.0
            t1 = 0.5 * PI * (i + 1) / 6.0
            x0 = cx + (r_dome + 0.04) * math.cos(t0) * ca
            y0 = cy + (r_dome + 0.04) * math.cos(t0) * sa
            z0 = z_eave + (h_dome + 0.03) * math.sin(t0)
            x1 = cx + (r_dome + 0.04) * math.cos(t1) * ca
            y1 = cy + (r_dome + 0.04) * math.cos(t1) * sa
            z1 = z_eave + (h_dome + 0.03) * math.sin(t1)
            line_box(x0, y0, z0, x1, y1, z1, 0.06, 0.06, 'copper')

    # Lantern Cupola (Z = 17.90 .. 21.05)
    frustum(cx, cy, 17.75, 18.18, 1.18, 1.08, 24, 'copper')
    frustum(cx, cy, 18.18, 18.42, 1.04, 1.04, 24, 'gold')
    frustum(cx, cy, 18.42, 19.55, 0.88, 0.88, 16, 'slate')
    # Tiny dark glass window panels around lantern
    for k in range(8):
        ad = 45.0 * k
        ar = ad * DEG
        rbox(cx + math.cos(ar) * 0.88, cy + math.sin(ar) * 0.88, 18.98, 0.0, -0.04, 0.0, 0.34, 0.08, 0.72, 'glass', ad + 90.0)
    frustum(cx, cy, 19.55, 19.72, 1.02, 1.06, 16, 'gold')
    frustum(cx, cy, 19.72, 20.52, 1.08, 0.14, 16, 'slate')
    frustum(cx, cy, 20.52, 20.78, 0.18, 0.14, 12, 'gold')
    frustum(cx, cy, 20.78, 21.08, 0.06, 0.02, 12, 'gold')


# ---------------------------------------------------------------------------
# 4. WEST WING (Longer 3-story wing: x = -17..-9, y = -4..+14)
# ---------------------------------------------------------------------------

def build_west_wing():
    x0 = -17.0
    x1 = -9.0
    xc = -13.0
    y0 = -4.0
    y1 = 14.0
    yc = 0.5 * (y0 + y1)
    hw = 4.0
    hd = 0.5 * (y1 - y0)

    z_plinth = 0.90
    z_f1 = 4.90
    z_f2 = 9.00
    z_f3 = 13.00
    z_eave = 13.25
    z_ridge = 17.10

    # Stone plinth & brick body
    sq_prism(xc, yc, 0.0, z_plinth, hw + 0.14, hd + 0.14, 'stone')
    sq_prism(xc, yc, z_plinth, z_f3, hw, hd, 'brick')

    # Horizontal ivory belt courses & cornice
    box(xc, yc, z_f1 + 0.14, 2.0 * hw + 0.34, 2.0 * hd + 0.34, 0.30, 'ivory')
    box(xc, yc, z_f2 + 0.12, 2.0 * hw + 0.28, 2.0 * hd + 0.28, 0.26, 'ivory')
    box(xc, yc, z_f3 + 0.12, 2.0 * hw + 0.44, 2.0 * hd + 0.44, 0.30, 'ivory')
    box(xc, yc, z_f3 + 0.30, 2.0 * hw + 0.64, 2.0 * hd + 0.64, 0.16, 'stone')

    # Corner quoins at north end of West Wing
    quoins(x0, y1, z_plinth, z_f3, 0.62, 0.38, 0.34, 0.48, sx=-1, sy=1)
    quoins(x1, y1, z_plinth, z_f3, 0.62, 0.38, 0.34, 0.48, sx=1, sy=1)

    # North brick gable + copper rakes
    draw_gable_y(y1 - 0.22, xc, hw, z_f3, z_ridge, 0.44, 0.56)

    # North gable wall windows (3 bays)
    for wx in (-15.30, -13.00, -10.70):
        draw_window(wx, y1, z_plinth + 0.25, 1.38, 3.15, rz=180.0, arched=True, panes_x=2, panes_y=3)
        draw_window(wx, y1, z_f1 + 0.34, 1.38, 2.95, rz=180.0, arched=False, panes_x=2, panes_y=3)
        draw_window(wx, y1, z_f2 + 0.34, 1.38, 2.70, rz=180.0, arched=False, panes_x=2, panes_y=3)

    # West outer wall (-X = -17) & East courtyard wall (+X = -9): 5 bays
    bay_ys = [-2.2, 1.4, 5.0, 8.6, 12.2]
    for wy in bay_ys:
        # West outer face
        draw_window(x0, wy, z_plinth + 0.25, 1.42, 3.15, rz=-90.0, arched=True, panes_x=2, panes_y=3)
        draw_window(x0, wy, z_f1 + 0.34, 1.42, 2.95, rz=-90.0, arched=False, panes_x=2, panes_y=3)
        draw_window(x0, wy, z_f2 + 0.34, 1.42, 2.70, rz=-90.0, arched=False, panes_x=2, panes_y=3)
        # East courtyard face (skip Floor 2 window right at glass bridge intersection y=+2.5)
        draw_window(x1, wy, z_plinth + 0.25, 1.42, 3.15, rz=90.0, arched=True, panes_x=2, panes_y=3)
        if abs(wy - 2.5) > 1.8:
            draw_window(x1, wy, z_f1 + 0.34, 1.42, 2.95, rz=90.0, arched=False, panes_x=2, panes_y=3)
        draw_window(x1, wy, z_f2 + 0.34, 1.42, 2.70, rz=90.0, arched=False, panes_x=2, panes_y=3)

    # Two courtyard Floor-2 cantilevered balconies flanking the glass bridge (visible in top view!)
    draw_balcony_x(-3.40, 0.50, x1, z_f1 + 0.28, outward_dir=1, depth=0.95)
    draw_balcony_x(4.50, 12.80, x1, z_f1 + 0.28, outward_dir=1, depth=0.95)

    # Pitched slate roof (clipped cleanly to valley lines |x+13| = y+8 so no overlap with front range!)
    run_x = 4.55
    rise_z = z_ridge - z_eave
    slope_deg = math.atan2(rise_z, run_x) * RAD
    y_roof_max = y1 + 0.55
    n_strips = 22
    for side in (-1.0, 1.0):
        # ry sign: west slope (-1) rises toward +X -> ry = -slope_deg; east slope (+1) -> ry = +slope_deg
        ry_ang = -slope_deg if side < 0 else slope_deg
        for i in range(n_strips):
            dx0 = run_x * i / n_strips
            dx1 = run_x * (i + 1) / n_strips
            dxm = 0.5 * (dx0 + dx1)
            xm = xc + side * dxm
            y_start = -8.0 + dxm
            len_y = y_roof_max - y_start
            if len_y > 0.10:
                ym = 0.5 * (y_start + y_roof_max)
                zm = z_ridge - dxm * rise_z / run_x
                seg_w = (dx1 - dx0) / math.cos(slope_deg * DEG) + 0.04
                box(xm, ym, zm, seg_w, len_y, 0.22, 'slate', 0.0, ry_ang, 0.0)
        # Copper eave strip (starts north of front range roof y=-3.45)
        box(xc + side * run_x, 0.5 * (-3.45 + y_roof_max), z_eave - 0.02, 0.26, y_roof_max + 3.45, 0.20, 'copper')

    # Standing-seam ribs running horizontally across the wing roof slopes
    n_ribs = 22
    for j in range(n_ribs + 1):
        ry_pos = -7.6 + (y_roof_max + 7.6) * j / n_ribs
        if ry_pos < -3.45:
            max_dx = max(0.25, ry_pos + 8.0)
        else:
            max_dx = run_x
        if max_dx > 0.20:
            rib_len = math.sqrt(max_dx * max_dx + (max_dx * rise_z / run_x) ** 2)
            zm = z_ridge - 0.5 * max_dx * rise_z / run_x + 0.14
            box(xc - 0.5 * max_dx, ry_pos, zm, rib_len, 0.09, 0.10, 'slate', 0.0, -slope_deg, 0.0)
            box(xc + 0.5 * max_dx, ry_pos, zm, rib_len, 0.09, 0.10, 'slate', 0.0, slope_deg, 0.0)

    # Copper ridge cap (stops cleanly at main ridge y=-8.0)
    box(xc, 0.5 * (-8.0 + y_roof_max), z_ridge + 0.18, 0.42, y_roof_max + 8.0 + 0.10, 0.28, 'copper')

    # Two brick chimneys on the East (courtyard) slope near ridge
    draw_chimney(-11.35, -1.0, 14.2, 18.70, 1.18, 1.18)
    draw_chimney(-11.35, 10.2, 14.2, 18.70, 1.18, 1.18)


# ---------------------------------------------------------------------------
# 5. EAST WING (Shorter 2-story wing: x = +9..+17, y = -4..+7.8)
# ---------------------------------------------------------------------------

def build_east_wing():
    x0 = 9.0
    x1 = 17.0
    xc = 13.0
    y0 = -4.0
    y1 = 7.8
    yc = 0.5 * (y0 + y1)
    hw = 4.0
    hd = 0.5 * (y1 - y0)

    z_plinth = 0.90
    z_f1 = 4.90
    z_f2 = 9.00
    z_eave = 9.25
    z_ridge = 12.80

    # Stone plinth & brick body (2 stories!)
    sq_prism(xc, yc, 0.0, z_plinth, hw + 0.14, hd + 0.14, 'stone')
    sq_prism(xc, yc, z_plinth, z_f2, hw, hd, 'brick')

    # Horizontal ivory belt courses & cornice
    box(xc, yc, z_f1 + 0.14, 2.0 * hw + 0.34, 2.0 * hd + 0.34, 0.30, 'ivory')
    box(xc, yc, z_f2 + 0.12, 2.0 * hw + 0.44, 2.0 * hd + 0.44, 0.30, 'ivory')
    box(xc, yc, z_f2 + 0.30, 2.0 * hw + 0.64, 2.0 * hd + 0.64, 0.16, 'stone')

    # Corner quoins at north end
    quoins(x0, y1, z_plinth, z_f2, 0.62, 0.38, 0.34, 0.48, sx=-1, sy=1)
    quoins(x1, y1, z_plinth, z_f2, 0.62, 0.38, 0.34, 0.48, sx=1, sy=1)

    # North brick gable + copper rakes
    draw_gable_y(y1 - 0.22, xc, hw, z_f2, z_ridge, 0.44, 0.56)

    # North gable wall windows (3 bays)
    for wx in (10.70, 13.00, 15.30):
        draw_window(wx, y1, z_plinth + 0.25, 1.38, 3.15, rz=180.0, arched=True, panes_x=2, panes_y=3)
        draw_window(wx, y1, z_f1 + 0.34, 1.38, 2.75, rz=180.0, arched=False, panes_x=2, panes_y=3)

    # East outer wall (+X = +17) & West courtyard wall (-X = +9): 4 bays
    bay_ys = [-2.4, 0.6, 3.6, 6.6]
    for wy in bay_ys:
        draw_window(x1, wy, z_plinth + 0.25, 1.40, 3.15, rz=90.0, arched=True, panes_x=2, panes_y=3)
        draw_window(x1, wy, z_f1 + 0.34, 1.40, 2.75, rz=90.0, arched=False, panes_x=2, panes_y=3)
        # Inner courtyard wall (skip bridge intersection on Floor 2!)
        draw_window(x0, wy, z_plinth + 0.25, 1.40, 3.15, rz=-90.0, arched=True, panes_x=2, panes_y=3)
        if abs(wy - 2.5) > 2.1:
            draw_window(x0, wy, z_f1 + 0.34, 1.40, 2.75, rz=-90.0, arched=False, panes_x=2, panes_y=3)

    # Pitched slate roof (stops cleanly against Front Range north wall at y=-4.0)
    run_x = 4.55
    rise_z = z_ridge - z_eave
    slope_len = math.sqrt(run_x * run_x + rise_z * rise_z)
    slope_deg = math.atan2(rise_z, run_x) * RAD
    roof_d = (y1 + 0.55) - y0
    roof_yc = 0.5 * (y0 + y1 + 0.55)
    box(xc - 0.5 * run_x, roof_yc, 0.5 * (z_eave + z_ridge), slope_len, roof_d, 0.22, 'slate', 0.0, -slope_deg, 0.0)
    box(xc + 0.5 * run_x, roof_yc, 0.5 * (z_eave + z_ridge), slope_len, roof_d, 0.22, 'slate', 0.0, slope_deg, 0.0)

    # Standing-seam ribs along roof slopes
    n_ribs = 16
    for j in range(n_ribs + 1):
        ry_pos = y0 + 0.2 + (roof_d - 0.4) * j / n_ribs
        box(xc - 0.5 * run_x, ry_pos, 0.5 * (z_eave + z_ridge) + 0.14,
            slope_len, 0.09, 0.10, 'slate', 0.0, -slope_deg, 0.0)
        box(xc + 0.5 * run_x, ry_pos, 0.5 * (z_eave + z_ridge) + 0.14,
            slope_len, 0.09, 0.10, 'slate', 0.0, slope_deg, 0.0)

    # Copper ridge cap & eave trim strips
    box(xc, roof_yc, z_ridge + 0.18, 0.42, roof_d + 0.12, 0.28, 'copper')
    box(xc - run_x, roof_yc, z_eave - 0.02, 0.26, roof_d + 0.08, 0.20, 'copper')
    box(xc + run_x, roof_yc, z_eave - 0.02, 0.26, roof_d + 0.08, 0.20, 'copper')

    # Two brick chimneys on the East (outer) slope near ridge
    draw_chimney(14.65, -0.9, 10.0, 14.35, 1.18, 1.18)
    draw_chimney(14.65, 5.2, 10.0, 14.35, 1.18, 1.18)


# ---------------------------------------------------------------------------
# 6. GLASS BRIDGE (Barrel-vaulted glazed corridor spanning x = -9..+9)
# ---------------------------------------------------------------------------

def build_glass_bridge():
    x0 = -9.0
    x1 = 9.0
    span = x1 - x0
    xc = 0.0
    yc = 2.50
    w_b = 3.40  # y = 0.80 .. 4.20
    hw = 0.5 * w_b
    y_s = yc - hw
    y_n = yc + hw

    z_truss = 4.25
    z_floor = 5.22
    z_wall_top = 7.45
    r_vault = hw  # 1.70 m -> crown at Z = 9.15

    # Deck slab & side curbs
    box(xc, yc, z_floor, span + 0.20, w_b + 0.18, 0.22, 'slate')
    box(xc, y_s - 0.06, z_floor + 0.08, span + 0.16, 0.18, 0.26, 'iron')
    box(xc, y_n + 0.06, z_floor + 0.08, span + 0.16, 0.18, 0.26, 'iron')

    # Under-deck dark iron Warren truss (both north & south sides + cross-ties)
    n_bays = 12
    dx = span / n_bays
    for yf in (y_s + 0.10, y_n - 0.10):
        # Bottom chord
        box(xc, yf, z_truss, span, 0.14, 0.14, 'iron')
        # Vertical posts
        for i in range(n_bays + 1):
            px = x0 + i * dx
            box(px, yf, 0.5 * (z_truss + z_floor), 0.11, 0.11, z_floor - z_truss, 'iron')
        # Diagonal bracing
        for i in range(n_bays):
            px0 = x0 + i * dx
            px1 = px0 + dx
            line_box(px0, yf, z_truss, px1, yf, z_floor - 0.08, 0.08, 0.08, 'iron')
            line_box(px0, yf, z_floor - 0.08, px1, yf, z_truss, 0.08, 0.08, 'iron')
    # Cross-beams tying north & south bottom chords together
    for i in range(0, n_bays + 1, 2):
        px = x0 + i * dx
        box(px, yc, z_truss, 0.11, w_b - 0.14, 0.10, 'iron')

    # Vertical iron support column pair under east end near spiral stair (matches rear iso!)
    for yf in (y_s + 0.16, y_n - 0.16):
        frustum(6.85, yf, 0.0, z_truss, 0.14, 0.12, 12, 'iron')
        box(6.85, yf, 0.16, 0.42, 0.42, 0.32, 'stone')

    # Glazed side walls (north & south)
    z_wc = 0.5 * (z_floor + 0.12 + z_wall_top)
    h_w = z_wall_top - (z_floor + 0.12)
    for yf in (y_s + 0.04, y_n - 0.04):
        box(xc, yf, z_wc, span - 0.04, 0.08, h_w, 'glass')
        # Horizontal transom & top cornice beam (copper/gold accent visible in rear iso!)
        box(xc, yf, z_floor + 0.95, span, 0.12, 0.09, 'iron')
        box(xc, yf, z_wall_top, span + 0.10, 0.20, 0.16, 'copper')
        # Vertical mullions matching roof ribs
        for i in range(n_bays + 1):
            px = x0 + i * dx
            box(px, yf, z_wc, 0.11, 0.14, h_w + 0.06, 'gold' if i % 2 == 0 else 'iron')

    # Barrel-vaulted glazed roof (10 angled glass strips spanning full 18m length)
    n_arc = 10
    for k in range(n_arc):
        a0 = PI * k / n_arc
        a1 = PI * (k + 1) / n_arc
        am = 0.5 * (a0 + a1)
        chord = 2.0 * r_vault * math.sin(0.5 * (a1 - a0)) + 0.04
        py = yc - r_vault * math.cos(am)
        pz = z_wall_top + r_vault * math.sin(am)
        # Rotate around X so flat slab is tangent to barrel vault
        tilt = (0.5 * PI - am) * RAD
        box(xc, py, pz, span, chord, 0.07, 'glass', tilt, 0.0, 0.0)

    # 13 curved copper/iron hoop arches over the glass barrel vault
    r_rib = r_vault + 0.05
    for i in range(n_bays + 1):
        px = x0 + i * dx
        for k in range(n_arc):
            a0 = PI * k / n_arc
            a1 = PI * (k + 1) / n_arc
            am = 0.5 * (a0 + a1)
            chord = 2.0 * r_rib * math.sin(0.5 * (a1 - a0)) + 0.05
            py = yc - r_rib * math.cos(am)
            pz = z_wall_top + r_rib * math.sin(am)
            tilt = (0.5 * PI - am) * RAD
            box(px, py, pz, 0.11, chord, 0.11, 'copper', tilt, 0.0, 0.0)

    # Longitudinal copper ridge spine on barrel vault
    box(xc, yc, z_wall_top + r_vault + 0.09, span + 0.08, 0.18, 0.12, 'copper')


# ---------------------------------------------------------------------------
# 7. SPIRAL STAIR (Attached to north edge of East Wing, visible through Arch 3)
# ---------------------------------------------------------------------------

def build_spiral_stair():
    cx = 6.65
    cy = 9.85
    r_out = 2.05
    r_in = 0.18
    z0 = 0.0
    z_top = 5.22

    # Central iron column + stone base + finial cap
    frustum(cx, cy, 0.0, 0.24, 0.34, 0.28, 16, 'stone')
    frustum(cx, cy, 0.24, z_top + 1.18, 0.18, 0.16, 16, 'iron')
    frustum(cx, cy, z_top + 1.18, z_top + 1.38, 0.22, 0.08, 16, 'gold')

    # Solid circular wood landing cap? No, open helical steps that overlap in top view!
    n_steps = 28
    turn_deg = 400.0
    start_deg = 215.0  # Starts on ground facing outward (-X, -Y)
    dz = (z_top - 0.18) / n_steps
    pts_rail = []
    for i in range(n_steps):
        ang_d = start_deg + turn_deg * i / n_steps
        ang_r = ang_d * DEG
        zt = 0.18 + i * dz
        # Outer fan tread (wide enough to form a solid circle from top view, crisp gap vertically)
        r_mid_out = 0.5 * (0.80 + r_out)
        rbox(cx, cy, zt, r_mid_out, 0.0, 0.0, r_out - 0.75, 0.64, 0.09, 'wood', ang_d)
        # Inner tread bridging tightly to central pole
        r_mid_in = 0.5 * (r_in + 1.05)
        rbox(cx, cy, zt, r_mid_in, 0.0, 0.0, 1.05 - r_in + 0.06, 0.34, 0.09, 'wood', ang_d)
        # Outer vertical iron baluster
        bx = cx + math.cos(ang_r) * (r_out - 0.08)
        by = cy + math.sin(ang_r) * (r_out - 0.08)
        box(bx, by, zt + 0.50, 0.055, 0.055, 1.00, 'iron')
        pts_rail.append((bx, by, zt + 1.00))

    # Continuous helical iron outer handrail connecting baluster tops
    for i in range(len(pts_rail) - 1):
        p0 = pts_rail[i]
        p1 = pts_rail[i + 1]
        line_box(p0[0], p0[1], p0[2], p1[0], p1[1], p1[2], 0.075, 0.075, 'iron')

    # Solid top landing ring wedge + walkway connecting stair cleanly to East Wing corner & bridge level
    box(8.15, 8.65, z_top - 0.06, 2.25, 1.95, 0.16, 'wood')
    box(8.15, 9.60, z_top + 0.94, 2.25, 0.08, 0.07, 'iron')
    for k in range(7):
        px = 7.15 + 1.85 * k / 6.0
        box(px, 9.60, z_top + 0.44, 0.05, 0.05, 0.96, 'iron')


# ---------------------------------------------------------------------------
# Assemble entire complex
# ---------------------------------------------------------------------------

build_front_range()
build_clock_tower()
build_rotunda()
build_west_wing()
build_east_wing()
build_glass_bridge()
build_spiral_stair()

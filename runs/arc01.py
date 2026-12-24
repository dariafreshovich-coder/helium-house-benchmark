# Procedural 3D reconstruction of arcade.png (arc01)
# Z up, ground Z=0. Main brick wall block 18 x 10 m centered at X=Y=0, front faces -Y.

# ---- Core dimensions ----
W_MAIN = 18.0
D_MAIN = 10.0
HX = W_MAIN / 2.0  # 9.0
HY = D_MAIN / 2.0  # 5.0

# Vertical levels
Z_PLINTH = 0.65
Z_BASE_TRIM = 0.78
H_BELT = 0.26
H_STORY_1 = 2.87  # 0.78 -> 3.65
H_STORY = 2.79    # 3.91 -> 6.70, 6.96 -> 9.75

Z_S1_BOT = Z_BASE_TRIM           # 0.78
Z_S1_TOP = Z_S1_BOT + H_STORY_1  # 3.65
Z_B1_BOT = Z_S1_TOP              # 3.65
Z_B1_TOP = Z_B1_BOT + H_BELT     # 3.91

Z_S2_BOT = Z_B1_TOP              # 3.91
Z_S2_TOP = Z_S2_BOT + H_STORY    # 6.70
Z_B2_BOT = Z_S2_TOP              # 6.70
Z_B2_TOP = Z_B2_BOT + H_BELT     # 6.96

Z_S3_BOT = Z_B2_TOP              # 6.96
Z_S3_TOP = Z_S3_BOT + H_STORY    # 9.75

Z_CORN_BOT = Z_S3_TOP            # 9.75
Z_CORN_TOP = 10.15

# Roof geometry
ROOF_OV_X = 0.42
ROOF_OV_Y = 0.45
ROOF_HALF_W = HX + ROOF_OV_X     # 9.42
ROOF_HALF_D = HY + ROOF_OV_Y     # 5.45
T_ROOF = 0.16
Z_RIDGE = 13.55
Z_EAVES_CTR = 10.18
ROOF_RISE = Z_RIDGE - Z_EAVES_CTR  # 3.37
ROOF_SLOPE = ROOF_RISE / ROOF_HALF_D
PITCH_RAD = math.atan(ROOF_SLOPE)
PITCH_DEG = math.degrees(PITCH_RAD)
COS_P = math.cos(PITCH_RAD)
SIN_P = math.sin(PITCH_RAD)

# Bay centers
FRONT_XS = [-6.75, -4.50, -2.25, 0.0, 2.25, 4.50, 6.75]
SIDE_YS = [-2.70, 0.0, 2.70]
STORY_BOTS = [Z_S1_BOT, Z_S2_BOT, Z_S3_BOT]
STORY_TOPS = [Z_S1_TOP, Z_S2_TOP, Z_S3_TOP]

# ---- Helper functions ----
def bz(x, y, z0, z1, w, d, m, rx=0, ry=0, rz=0):
    box(x, y, (z0 + z1) * 0.5, w, d, z1 - z0, m, rx, ry, rz)


def roof_zc(ay):
    return Z_RIDGE - ROOF_SLOPE * ay


def roof_y_at_z(z):
    return (Z_RIDGE - z) / ROOF_SLOPE


def build_shell():
    # Stone plinth
    bz(0.0, 0.0, 0.0, Z_PLINTH, W_MAIN + 0.18, D_MAIN + 0.18, "stone")
    # Ivory water-table molding on top of plinth
    bz(0.0, 0.0, Z_PLINTH, Z_BASE_TRIM, W_MAIN + 0.24, D_MAIN + 0.24, "ivory")
    bz(0.0, 0.0, Z_BASE_TRIM - 0.04, Z_BASE_TRIM, W_MAIN + 0.28, D_MAIN + 0.28, "ivory")

    # Main brick wall block (18 x 10 m)
    bz(0.0, 0.0, Z_BASE_TRIM, Z_CORN_BOT, W_MAIN, D_MAIN, "brick")
    # Fill brick behind cornice
    bz(0.0, 0.0, Z_CORN_BOT, Z_CORN_TOP, W_MAIN, D_MAIN, "brick")

    # Horizontal belt courses between stories
    for zb, zt in zip([Z_B1_BOT, Z_B2_BOT], [Z_B1_TOP, Z_B2_TOP]):
        zm1 = zb + 0.06
        zm2 = zt - 0.07
        bz(0.0, 0.0, zb, zm1, W_MAIN + 0.22, D_MAIN + 0.22, "ivory")
        bz(0.0, 0.0, zm1, zm2, W_MAIN + 0.26, D_MAIN + 0.26, "ivory")
        bz(0.0, 0.0, zm2, zt, W_MAIN + 0.34, D_MAIN + 0.34, "ivory")

    # Stepped eaves cornice (wraps all 4 sides)
    bz(0.0, 0.0, Z_CORN_BOT, Z_CORN_BOT + 0.11, W_MAIN + 0.30, D_MAIN + 0.30, "ivory")
    bz(0.0, 0.0, Z_CORN_BOT + 0.11, Z_CORN_BOT + 0.24, W_MAIN + 0.50, D_MAIN + 0.50, "ivory")
    bz(0.0, 0.0, Z_CORN_BOT + 0.24, Z_CORN_TOP, W_MAIN + 0.74, D_MAIN + 0.74, "ivory")


def build_quoins():
    q_long = 0.86
    q_short = 0.46
    q_proj = 0.10
    q_h = 0.48
    q_t = 0.20  # overlap thickness into corner

    # 5 alternating quoins per story, continuous parity across floors
    idx = 0
    for zb, zt in zip(STORY_BOTS, STORY_TOPS):
        clear_h = zt - zb
        step = (clear_h - 0.06) / 5.0
        for k in range(5):
            qz0 = zb + 0.03 + k * step + (step - q_h) * 0.5
            qz1 = qz0 + q_h
            # Even idx: long on front/rear (X), short on sides (Y)
            if idx % 2 == 0:
                wx = q_long
                dy = q_short
            else:
                wx = q_short
                dy = q_long
            for sx in [-1, 1]:
                for sy in [-1, 1]:
                    # Front/rear face slab wrapping past corner by q_proj
                    cx_f = sx * (HX + q_proj - (wx + q_proj) * 0.5)
                    cy_f = sy * (HY + q_proj - q_t * 0.5)
                    bz(cx_f, cy_f, qz0, qz1, wx + q_proj, q_t, "ivory")
                    # Side face slab wrapping past corner by q_proj
                    cx_s = sx * (HX + q_proj - q_t * 0.5)
                    cy_s = sy * (HY + q_proj - (dy + q_proj) * 0.5)
                    bz(cx_s, cy_s, qz0, qz1, q_t, dy + q_proj, "ivory")
            idx += 1


def build_window_front(cx, z_bot):
    # Window facing -Y at front wall Y = -HY
    w_gl = 1.22
    h_gl = 1.74
    jamb = 0.14
    w_out = w_gl + 2.0 * jamb   # 1.50
    w_sill = w_out + 0.18       # 1.68
    w_lint = w_out + 0.16       # 1.66
    w_cap = w_out + 0.24        # 1.74

    z_sill_bot = z_bot + 0.36
    z_gl_bot = z_sill_bot + 0.14
    z_gl_top = z_gl_bot + h_gl
    z_lint_top = z_gl_top + 0.17
    z_cap_top = z_lint_top + 0.08
    z_transom = z_gl_bot + h_gl * 0.62

    yw = -HY

    # Recessed glass pane
    bz(cx, yw - 0.015, z_gl_bot, z_gl_top, w_gl, 0.11, "glass")

    # Outer ivory jambs
    for s in [-1, 1]:
        jx = cx + s * (w_gl * 0.5 + jamb * 0.5)
        bz(jx, yw - 0.06, z_gl_bot, z_gl_top, jamb, 0.14, "ivory")

    # Inner sash border rails
    bz(cx, yw - 0.05, z_gl_bot, z_gl_bot + 0.07, w_gl + 0.02, 0.10, "ivory")
    bz(cx, yw - 0.05, z_gl_top - 0.07, z_gl_top, w_gl + 0.02, 0.10, "ivory")
    for s in [-1, 1]:
        bz(cx + s * (w_gl * 0.5 - 0.03), yw - 0.05, z_gl_bot, z_gl_top, 0.06, 0.10, "ivory")

    # Center vertical mullion & upper horizontal transom
    bz(cx, yw - 0.055, z_gl_bot, z_gl_top, 0.07, 0.09, "ivory")
    bz(cx, yw - 0.055, z_transom - 0.035, z_transom + 0.035, w_gl, 0.09, "ivory")

    # Projecting sill & two small corbels underneath
    bz(cx, yw - 0.09, z_sill_bot, z_gl_bot, w_sill, 0.20, "ivory")
    for s in [-1, 1]:
        bz(cx + s * (w_out * 0.5 - 0.12), yw - 0.065, z_sill_bot - 0.14, z_sill_bot, 0.14, 0.15, "ivory")

    # Projecting lintel header & top crown lip
    bz(cx, yw - 0.075, z_gl_top, z_lint_top, w_lint, 0.17, "ivory")
    bz(cx, yw - 0.095, z_lint_top, z_cap_top, w_cap, 0.21, "ivory")


def build_window_side(sx, cy, z_bot):
    # Window facing sx * +X at side wall X = sx * HX
    w_gl = 1.22
    h_gl = 1.74
    jamb = 0.14
    w_out = w_gl + 2.0 * jamb   # 1.50
    w_sill = w_out + 0.18       # 1.68
    w_lint = w_out + 0.16       # 1.66
    w_cap = w_out + 0.24        # 1.74

    z_sill_bot = z_bot + 0.36
    z_gl_bot = z_sill_bot + 0.14
    z_gl_top = z_gl_bot + h_gl
    z_lint_top = z_gl_top + 0.17
    z_cap_top = z_lint_top + 0.08
    z_transom = z_gl_bot + h_gl * 0.62

    xw = sx * HX

    # Recessed glass pane
    bz(xw + sx * 0.015, cy, z_gl_bot, z_gl_top, 0.11, w_gl, "glass")

    # Outer ivory jambs
    for s in [-1, 1]:
        jy = cy + s * (w_gl * 0.5 + jamb * 0.5)
        bz(xw + sx * 0.06, jy, z_gl_bot, z_gl_top, 0.14, jamb, "ivory")

    # Inner sash border rails
    bz(xw + sx * 0.05, cy, z_gl_bot, z_gl_bot + 0.07, 0.10, w_gl + 0.02, "ivory")
    bz(xw + sx * 0.05, cy, z_gl_top - 0.07, z_gl_top, 0.10, w_gl + 0.02, "ivory")
    for s in [-1, 1]:
        bz(xw + sx * 0.05, cy + s * (w_gl * 0.5 - 0.03), z_gl_bot, z_gl_top, 0.10, 0.06, "ivory")

    # Center vertical mullion & upper horizontal transom
    bz(xw + sx * 0.055, cy, z_gl_bot, z_gl_top, 0.09, 0.07, "ivory")
    bz(xw + sx * 0.055, cy, z_transom - 0.035, z_transom + 0.035, 0.09, w_gl, "ivory")

    # Projecting sill & two small corbels underneath
    bz(xw + sx * 0.09, cy, z_sill_bot, z_gl_bot, 0.20, w_sill, "ivory")
    for s in [-1, 1]:
        bz(xw + sx * 0.065, cy + s * (w_out * 0.5 - 0.12), z_sill_bot - 0.14, z_sill_bot, 0.15, 0.14, "ivory")

    # Projecting lintel header & top crown lip
    bz(xw + sx * 0.075, cy, z_gl_top, z_lint_top, 0.17, w_lint, "ivory")
    bz(xw + sx * 0.095, cy, z_lint_top, z_cap_top, 0.21, w_cap, "ivory")


def build_all_windows():
    # Front wall: 7 bays across 3 floors (except center ground floor = entrance)
    for fi, zb in enumerate(STORY_BOTS):
        for bi, cx in enumerate(FRONT_XS):
            if fi == 0 and bi == 3:
                continue
            build_window_front(cx, zb)

    # Left (-X) and Right (+X) end walls: 3 x 3 windows mirrored
    for sx in [-1, 1]:
        for zb in STORY_BOTS:
            for cy in SIDE_YS:
                build_window_side(sx, cy, zb)


def build_balcony(x0, x1, z_deck_top, n_brackets):
    cx = (x0 + x1) * 0.5
    bw = x1 - x0
    bd = 0.98
    y_wall = -HY
    y_front = y_wall - bd
    yc = (y_wall + y_front) * 0.5
    t_deck = 0.10
    z_deck_bot = z_deck_top - t_deck
    rail_h = 0.98
    z_top_rail = z_deck_top + rail_h
    z_bot_rail = z_deck_top + 0.10

    # Deck slab
    bz(cx, yc, z_deck_bot, z_deck_top, bw, bd + 0.04, "iron")
    # Slightly overhanging front/side rim band
    bz(cx, y_front, z_deck_bot - 0.02, z_deck_top + 0.02, bw + 0.04, 0.07, "iron")

    # Corner posts + gold ball finials
    post_w = 0.085
    for sx in [-1, 1]:
        px = cx + sx * (bw * 0.5 - post_w * 0.5)
        for py in [y_front + post_w * 0.5, y_wall - 0.04]:
            bz(px, py, z_deck_top, z_top_rail + 0.05, post_w, post_w, "iron")
            # Gold finial (octahedral-like stacked cross) on front corner posts
            if py < y_wall - 0.30:
                fz = z_top_rail + 0.115
                box(px, py, fz, 0.11, 0.11, 0.11, "gold")
                box(px, py, fz, 0.135, 0.085, 0.085, "gold")
                box(px, py, fz, 0.085, 0.135, 0.085, "gold")
                box(px, py, fz, 0.085, 0.085, 0.135, "gold")
            else:
                box(px, py, z_top_rail + 0.085, 0.08, 0.08, 0.08, "gold")

    # Intermediate stiffener posts on front edge
    n_mid = 1 if bw < 4.3 else 2
    for i in range(1, n_mid + 1):
        px = x0 + bw * (i / float(n_mid + 1))
        bz(px, y_front + 0.04, z_deck_top, z_top_rail + 0.02, 0.06, 0.06, "iron")

    # Front horizontal rails
    bz(cx, y_front + 0.04, z_top_rail - 0.05, z_top_rail + 0.01, bw - 0.04, 0.065, "iron")
    bz(cx, y_front + 0.04, z_top_rail - 0.17, z_top_rail - 0.13, bw - 0.04, 0.045, "iron")
    bz(cx, y_front + 0.04, z_bot_rail - 0.025, z_bot_rail + 0.025, bw - 0.04, 0.045, "iron")

    # Front vertical balusters
    bal_step = 0.145
    n_bal = int(round((bw - 0.18) / bal_step))
    for i in range(n_bal + 1):
        bx = x0 + 0.09 + (bw - 0.18) * (i / float(n_bal))
        bz(bx, y_front + 0.04, z_bot_rail, z_top_rail - 0.04, 0.032, 0.032, "iron")

    # Side return rails & balusters
    for sx in [-1, 1]:
        px = cx + sx * (bw * 0.5 - post_w * 0.5)
        bz(px, yc, z_top_rail - 0.05, z_top_rail + 0.01, 0.065, bd, "iron")
        bz(px, yc, z_top_rail - 0.17, z_top_rail - 0.13, 0.045, bd, "iron")
        bz(px, yc, z_bot_rail - 0.025, z_bot_rail + 0.025, 0.045, bd, "iron")
        n_sb = 6
        for j in range(1, n_sb):
            by = y_front + bd * (j / float(n_sb))
            bz(px, by, z_bot_rail, z_top_rail - 0.04, 0.032, 0.032, "iron")

    # Diagonal wrought-iron support brackets underneath deck
    if n_brackets == 2:
        br_xs = [x0 + bw * 0.20, x1 - bw * 0.20]
    else:
        br_xs = [x0 + bw * 0.14, cx, x1 - bw * 0.14]
    y_br_bot = y_wall
    z_br_bot = z_deck_bot - 0.56
    y_br_top = y_front + 0.14
    z_br_top = z_deck_bot + 0.01
    dy_br = y_br_bot - y_br_top
    dz_br = z_br_top - z_br_bot
    len_br = math.sqrt(dy_br * dy_br + dz_br * dz_br)
    ang_br = math.degrees(math.atan2(dz_br, dy_br))
    for brx in br_xs:
        box(brx, (y_br_bot + y_br_top) * 0.5, (z_br_bot + z_br_top) * 0.5,
            0.075, len_br, 0.075, "iron", rx=-ang_br)
        # Small wall mounting plate
        bz(brx, y_wall - 0.025, z_br_bot - 0.09, z_deck_bot, 0.11, 0.06, "iron")


def build_all_balconies():
    # Story 2 left balcony (Bays 1 & 2)
    build_balcony(-7.62, -3.58, Z_B1_TOP + 0.06, 2)
    # Story 2 right balcony (Bays 6 & 7)
    build_balcony(3.58, 7.62, Z_B1_TOP + 0.06, 2)
    # Story 3 center balcony (Bays 3, 4, 5)
    build_balcony(-2.52, 2.52, Z_B2_TOP + 0.06, 2)


def build_lantern(lx, z_ctr):
    y_wall = -HY
    ly = y_wall - 0.30
    # Wall backplate & horizontal bracket arm
    bz(lx, y_wall - 0.025, z_ctr - 0.10, z_ctr + 0.24, 0.10, 0.05, "iron")
    bz(lx, y_wall - 0.15, z_ctr + 0.14, z_ctr + 0.18, 0.045, 0.26, "iron")
    # Glowing gold body
    bz(lx, ly, z_ctr - 0.14, z_ctr + 0.12, 0.18, 0.18, "gold")
    # Thin iron corner cage bars
    for sx in [-1, 1]:
        for sy in [-1, 1]:
            bz(lx + sx * 0.095, ly + sy * 0.095, z_ctr - 0.15, z_ctr + 0.13, 0.025, 0.025, "iron")
    # Bottom tapered base
    bz(lx, ly, z_ctr - 0.18, z_ctr - 0.14, 0.21, 0.21, "iron")
    bz(lx, ly, z_ctr - 0.23, z_ctr - 0.18, 0.11, 0.11, "iron")
    # Stepped pyramid cap & finial
    bz(lx, ly, z_ctr + 0.12, z_ctr + 0.16, 0.24, 0.24, "iron")
    bz(lx, ly, z_ctr + 0.16, z_ctr + 0.21, 0.15, 0.15, "iron")
    bz(lx, ly, z_ctr + 0.21, z_ctr + 0.26, 0.06, 0.06, "iron")


def build_entrance():
    y_wall = -HY
    # 3 stone steps rising from Z=0 to top of plinth Z=0.65
    step_w = 2.66
    h_step = Z_PLINTH / 3.0
    bz(0.0, (y_wall - 0.08 + (y_wall - 1.44)) * 0.5, 0.0, h_step, step_w, 1.36, "stone")
    bz(0.0, (y_wall - 0.08 + (y_wall - 1.06)) * 0.5, h_step, 2.0 * h_step, step_w, 0.98, "stone")
    bz(0.0, (y_wall - 0.08 + (y_wall - 0.68)) * 0.5, 2.0 * h_step, Z_PLINTH, step_w, 0.60, "stone")

    # Slight overhanging nosing lip on each step
    for i, yf in enumerate([y_wall - 1.44, y_wall - 1.06, y_wall - 0.68]):
        zt = (i + 1) * h_step
        bz(0.0, yf - 0.02, zt - 0.045, zt, step_w + 0.04, 0.06, "stone")

    # Door surround (ivory)
    door_w = 1.56
    door_h = 2.22
    jamb_w = 0.18
    z_d0 = Z_PLINTH
    z_d1 = z_d0 + door_h  # 2.87

    for sx in [-1, 1]:
        bz(sx * (door_w * 0.5 + jamb_w * 0.5), y_wall - 0.06, z_d0, z_d1 + 0.12, jamb_w, 0.15, "ivory")
    bz(0.0, y_wall - 0.075, z_d1, z_d1 + 0.16, door_w + 2.0 * jamb_w + 0.12, 0.18, "ivory")

    # Double wood doors
    leaf_w = (door_w - 0.03) * 0.5  # 0.765
    for sx in [-1, 1]:
        lx = sx * (0.015 + leaf_w * 0.5)
        # Main wood leaf backing
        bz(lx, y_wall - 0.015, z_d0, z_d1, leaf_w, 0.09, "wood")
        # Raised wood stiles and rails framing lower panel & upper glass
        bz(lx, y_wall - 0.055, z_d0, z_d0 + 0.14, leaf_w, 0.04, "wood")
        bz(lx, y_wall - 0.055, z_d0 + 0.98, z_d0 + 1.14, leaf_w, 0.04, "wood")
        bz(lx, y_wall - 0.055, z_d1 - 0.12, z_d1, leaf_w, 0.04, "wood")
        for s2 in [-1, 1]:
            bz(lx + s2 * (leaf_w * 0.5 - 0.055), y_wall - 0.055, z_d0, z_d1, 0.11, 0.04, "wood")
        # Upper door glass window pane
        bz(lx, y_wall - 0.050, z_d0 + 1.14, z_d1 - 0.12, leaf_w - 0.22, 0.04, "glass")
        # Subtle lower panel recessed shadow framing
        bz(lx, y_wall - 0.048, z_d0 + 0.20, z_d0 + 0.92, leaf_w - 0.26, 0.03, "wood")
        # Gold door handle plate near center seam
        hx = sx * 0.095
        bz(hx, y_wall - 0.085, z_d0 + 0.92, z_d0 + 1.12, 0.045, 0.04, "gold")
        box(hx, y_wall - 0.115, z_d0 + 1.02, 0.055, 0.04, 0.055, "gold")

    # Striped awning (5 red + 4 ivory = 9 vertical stripes)
    aw_w = 2.22
    aw_d = 1.24
    y_aw_top = y_wall - 0.02
    z_aw_top = 3.16
    y_aw_front = y_aw_top - aw_d
    z_aw_front = 2.58
    dy_aw = y_aw_top - y_aw_front
    dz_aw = z_aw_top - z_aw_front
    len_aw = math.sqrt(dy_aw * dy_aw + dz_aw * dz_aw)
    ang_aw = math.degrees(math.atan2(dz_aw, dy_aw))
    t_aw = 0.075
    n_stripes = 9
    sw = aw_w / float(n_stripes)
    val_h = 0.22

    # Front & underside wall mounting bar
    bz(0.0, y_aw_top - 0.04, z_aw_top - 0.07, z_aw_top + 0.05, aw_w + 0.04, 0.10, "ivory")
    for i in range(n_stripes):
        sx_ctr = -aw_w * 0.5 + (i + 0.5) * sw
        mat = "red" if i % 2 == 0 else "ivory"
        # Sloped awning stripe
        box(sx_ctr, (y_aw_top + y_aw_front) * 0.5, (z_aw_top + z_aw_front) * 0.5,
            sw + 0.002, len_aw, t_aw, mat, rx=ang_aw)
        # Vertical hanging valance stripe flush at front lip
        bz(sx_ctr, y_aw_front, z_aw_front - val_h, z_aw_front + 0.025, sw + 0.002, 0.055, mat)

    # Flanking diagonal iron stay bars under awning outer corners
    for sx in [-1, 1]:
        ax = sx * (aw_w * 0.5 - 0.05)
        box(ax, (y_wall + y_aw_front + 0.05) * 0.5, z_aw_front - 0.04,
            0.04, aw_d - 0.08, 0.04, "iron")

    # Wall lanterns flanking front door
    for sx in [-1, 1]:
        build_lantern(sx * 1.24, 2.22)


def build_roof_and_gables():
    # Stacked brick gable end fill strictly inside the sloped slate roof
    n_slices = 32
    z0_g = Z_CORN_TOP - 0.04
    z1_g = Z_RIDGE - 0.12
    dh = (z1_g - z0_g) / float(n_slices)
    for i in range(n_slices):
        sz0 = z0_g + i * dh
        sz1 = sz0 + dh + 0.004
        ay_max = min(HY, roof_y_at_z(sz1 + 0.06))
        if ay_max > 0.05:
            bz(0.0, 0.0, sz0, sz1, W_MAIN, 2.0 * ay_max, "brick")

    # Main slate roof slopes
    slope_len = math.sqrt(ROOF_HALF_D * ROOF_HALF_D + ROOF_RISE * ROOF_RISE) + 0.16
    mid_y = ROOF_HALF_D * 0.5
    mid_z = (Z_RIDGE + Z_EAVES_CTR) * 0.5
    for sy in [-1, 1]:
        rx = PITCH_DEG if sy < 0 else -PITCH_DEG
        box(0.0, sy * mid_y, mid_z, 2.0 * ROOF_HALF_W, slope_len, T_ROOF, "slate", rx=rx)

    # Raised standing seams on both roof slopes
    n_half = 12
    seam_step = (ROOF_HALF_W - 0.22) / float(n_half)
    ny_off = (T_ROOF * 0.5 + 0.025) * SIN_P
    nz_off = (T_ROOF * 0.5 + 0.025) * COS_P
    for i in range(-n_half, n_half + 1):
        sx = i * seam_step
        for sy in [-1, 1]:
            rx = PITCH_DEG if sy < 0 else -PITCH_DEG
            box(sx, sy * (mid_y + ny_off), mid_z + nz_off, 0.055, slope_len - 0.06, 0.055, "slate", rx=rx)

    # Ivory raking verge boards / gable fascia under both roof ends
    for sx in [-1, 1]:
        vx = sx * (HX + 0.18)
        for sy in [-1, 1]:
            rx = PITCH_DEG if sy < 0 else -PITCH_DEG
            box(vx, sy * mid_y - sy * (0.14 * SIN_P), mid_z - 0.15 * COS_P,
                0.38, slope_len - 0.08, 0.20, "ivory", rx=rx)

    # Copper ridge cap
    bz(0.0, 0.0, Z_RIDGE - 0.02, Z_RIDGE + 0.22, 2.0 * ROOF_HALF_W + 0.06, 0.26, "copper")
    bz(0.0, 0.0, Z_RIDGE + 0.16, Z_RIDGE + 0.26, 2.0 * ROOF_HALF_W + 0.08, 0.16, "copper")

    # Copper eaves gutters on front and rear
    for sy in [-1, 1]:
        bz(0.0, sy * (ROOF_HALF_D + 0.04), Z_EAVES_CTR - 0.12, Z_EAVES_CTR + 0.08,
           2.0 * ROOF_HALF_W + 0.08, 0.22, "copper")
        bz(0.0, sy * (ROOF_HALF_D + 0.08), Z_EAVES_CTR + 0.04, Z_EAVES_CTR + 0.11,
           2.0 * ROOF_HALF_W + 0.10, 0.16, "copper")

    # 4 corner copper downpipes (mounted on front and rear faces)
    pipe_xs = [-8.28, 8.28]
    for sx_p in pipe_xs:
        for sy in [-1, 1]:
            py = sy * (HY + 0.17)
            # Vertical main pipe from ground to just below cornice
            bz(sx_p, py, 0.0, Z_CORN_BOT - 0.08, 0.13, 0.13, "copper")
            # Flared bottom shoe
            bz(sx_p, py + sy * 0.04, 0.0, 0.14, 0.16, 0.18, "copper")
            # Angled swan-neck bend up to gutter
            py_gut = sy * (ROOF_HALF_D + 0.02)
            z_b0 = Z_CORN_BOT - 0.10
            z_b1 = Z_EAVES_CTR - 0.05
            dy_sn = py_gut - py
            dz_sn = z_b1 - z_b0
            len_sn = math.sqrt(dy_sn * dy_sn + dz_sn * dz_sn)
            ang_sn = math.degrees(math.atan2(dz_sn, abs(dy_sn)))
            rx_sn = PITCH_DEG if sy < 0 else -PITCH_DEG
            box(sx_p, (py + py_gut) * 0.5, (z_b0 + z_b1) * 0.5,
                0.13, len_sn + 0.06, 0.13, "copper", rx=(ang_sn if sy < 0 else -ang_sn))
            # Wall strap collars along pipe height
            for cz in [1.20, 2.55, 3.78, 5.25, 6.83, 8.30, 9.55]:
                bz(sx_p, py - sy * 0.02, cz - 0.04, cz + 0.04, 0.19, 0.18, "copper")


def build_diamond_windows():
    # Centered diamond attic window on both left (-X) and right (+X) gable walls
    z_ctr = 11.78
    outer_side = 1.04
    glass_side = 0.78
    mull_len = 1.06

    for sx in [-1, 1]:
        xw = sx * HX
        # Outer ivory diamond frame (rotated 45 deg around X)
        box(xw + sx * 0.065, 0.0, z_ctr, 0.16, outer_side, outer_side, "ivory", rx=45)
        # Inner recessed glass diamond
        box(xw + sx * 0.095, 0.0, z_ctr, 0.12, glass_side, glass_side, "glass", rx=45)
        # Straight vertical and horizontal ivory mullions (+)
        box(xw + sx * 0.115, 0.0, z_ctr, 0.10, 0.075, mull_len, "ivory")
        box(xw + sx * 0.115, 0.0, z_ctr, 0.10, mull_len, 0.075, "ivory")


def build_dormer(cx):
    # Gabled front dormer centered at X = cx
    w_body = 1.56
    w_roof = 2.04
    y_front = -4.58
    y_over = y_front - 0.22  # front roof overhang
    z_roof_f = roof_zc(abs(y_front))  # ~10.72

    z_sill_bot = z_roof_f + 0.14      # ~10.86
    z_gl_bot = z_sill_bot + 0.12      # ~10.98
    w_gl = 1.04
    h_gl = 0.96
    z_gl_top = z_gl_bot + h_gl        # ~11.94
    z_eaves = z_gl_top + 0.14         # ~12.08
    z_peak = z_eaves + 0.56           # ~12.64

    # Front ivory surround face
    bz(cx, y_front + 0.06, z_roof_f - 0.15, z_eaves, w_body, 0.16, "ivory")
    # Recessed dark blue glass square window
    bz(cx, y_front - 0.015, z_gl_bot, z_gl_top, w_gl, 0.09, "glass")
    # Ivory 2x2 centered cross mullions
    bz(cx, y_front - 0.045, z_gl_bot, z_gl_top, 0.065, 0.06, "ivory")
    bz(cx, y_front - 0.045, (z_gl_bot + z_gl_top) * 0.5 - 0.032,
       (z_gl_bot + z_gl_top) * 0.5 + 0.032, w_gl, 0.06, "ivory")
    # Projecting sill
    bz(cx, y_front - 0.075, z_sill_bot, z_gl_bot, w_body + 0.14, 0.20, "ivory")

    # Ivory triangular pediment above dormer window
    n_ped = 12
    dh_p = (z_peak - z_eaves) / float(n_ped)
    for i in range(n_ped):
        pz0 = z_eaves + i * dh_p
        pz1 = pz0 + dh_p + 0.004
        frac = 1.0 - (i + 1) / float(n_ped)
        pw = max(0.08, (w_body + 0.06) * frac)
        bz(cx, y_front + 0.055, pz0, pz1, pw, 0.15, "ivory")

    # Brick cheek walls running horizontally back into main slate roof
    n_chk = 14
    z_c0 = z_roof_f - 0.08
    dh_c = (z_eaves - z_c0) / float(n_chk)
    for i in range(n_chk):
        cz0 = z_c0 + i * dh_c
        cz1 = cz0 + dh_c + 0.004
        y_back = -roof_y_at_z(cz1) + 0.30
        if y_back > y_front + 0.06:
            cd = y_back - (y_front + 0.06)
            cy_c = (y_front + 0.06 + y_back) * 0.5
            bz(cx, cy_c, cz0, cz1, w_body - 0.04, cd, "brick")

    # Attic triangle core behind ivory pediment
    for i in range(n_ped):
        pz0 = z_eaves + i * dh_p
        pz1 = pz0 + dh_p + 0.004
        frac = 1.0 - (i + 1) / float(n_ped)
        pw = max(0.08, (w_body - 0.06) * frac)
        y_back = -roof_y_at_z(pz1) + 0.25
        if y_back > y_front + 0.08:
            cd = y_back - (y_front + 0.08)
            cy_c = (y_front + 0.08 + y_back) * 0.5
            bz(cx, cy_c, pz0, pz1, pw, cd, "brick")

    # Pitched copper dormer roof slopes running back to meet main slate roof
    half_r = w_roof * 0.5  # 1.02
    rise_d = z_peak - z_eaves + 0.04  # 0.60
    ang_d = math.degrees(math.atan2(rise_d, half_r))
    slen_d = math.sqrt(half_r * half_r + rise_d * rise_d) + 0.06
    y_r_back = -roof_y_at_z(z_eaves + 0.05) + 0.45
    rd_len = y_r_back - y_over
    rd_cy = (y_over + y_r_back) * 0.5
    z_rmid = (z_eaves + z_peak) * 0.5 + 0.03

    for sx in [-1, 1]:
        ry = ang_d if sx > 0 else -ang_d
        box(cx + sx * half_r * 0.5, rd_cy, z_rmid, slen_d, rd_len, 0.11, "copper", ry=ry)
        # Ivory raking verge trim under front overhang of dormer roof
        box(cx + sx * (w_body * 0.5 - 0.02) * 0.5, y_front - 0.02, z_rmid - 0.06,
            slen_d - 0.18, 0.24, 0.09, "ivory", ry=ry)

    # Copper dormer ridge cap
    y_rg_back = -roof_y_at_z(z_peak) + 0.28
    rg_len = y_rg_back - y_over
    bz(cx, (y_over + y_rg_back) * 0.5, z_peak - 0.02, z_peak + 0.11, 0.18, rg_len, "copper")


def build_all_dormers():
    for cx in [-4.50, 0.0, 4.50]:
        build_dormer(cx)


def build_chimney(cx):
    cy = 0.92
    cw = 1.18
    cd = 0.94
    z_bot = 11.80
    z_top = 14.66

    # Brick shaft
    bz(cx, cy, z_bot, z_top, cw, cd, "brick")
    # Stepped brick necking band
    bz(cx, cy, z_top - 0.10, z_top + 0.06, cw + 0.10, cd + 0.10, "brick")
    # Overhanging dark slate cap slab
    bz(cx, cy, z_top + 0.06, z_top + 0.25, cw + 0.24, cd + 0.24, "slate")

    # 4 dark iron chimney pots in 2x2 grid
    z_pot_bot = z_top + 0.25
    for sx in [-1, 1]:
        for sy in [-1, 1]:
            px = cx + sx * 0.31
            py = cy + sy * 0.23
            bz(px, py, z_pot_bot, z_pot_bot + 0.42, 0.23, 0.23, "iron")
            bz(px, py, z_pot_bot + 0.42, z_pot_bot + 0.49, 0.28, 0.28, "iron")


def build_all_chimneys():
    for cx in [-4.50, 4.50]:
        build_chimney(cx)


# ---- Assemble house ----
build_shell()
build_quoins()
build_all_windows()
build_all_balconies()
build_entrance()
build_roof_and_gables()
build_diamond_windows()
build_all_dormers()
build_all_chimneys()

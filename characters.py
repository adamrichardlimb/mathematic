from glyph_system import Direction, Position, Ligature, CollisionPoint, Glyph

# Your definition of 'A'
a_col1_lig1 = Ligature(Direction.SOUTH, 1)
a_col1_lig2 = Ligature(Direction.NORTH, 1)
a_col1_lig3 = Ligature(Direction.EAST, 2)
a_col1 = CollisionPoint(Position.CENTER_LEFT, [a_col1_lig1, a_col1_lig2, a_col1_lig3])

a_col2_lig1 = Ligature(Direction.EAST, 2)
a_col2_lig2 = Ligature(Direction.SOUTH, 1)
a_col2 = CollisionPoint(Position.TOP_LEFT, [a_col2_lig1, a_col2_lig2])

a_col3_lig1 = Ligature(Direction.SOUTH, 1)
a_col3_lig2 = Ligature(Direction.NORTH, 1)
a_col3_lig3 = Ligature(Direction.WEST, 2)
a_col3 = CollisionPoint(Position.CENTER_RIGHT, [a_col3_lig1, a_col3_lig2, a_col3_lig3])

a_col4_lig1 = Ligature(Direction.WEST, 2)
a_col4_lig2 = Ligature(Direction.SOUTH, 1)
a_col4 = CollisionPoint(Position.TOP_RIGHT, [a_col4_lig1, a_col4_lig2])

LETTER_A = Glyph([a_col1, a_col2, a_col3, a_col4])


b_col1_lig1 = Ligature(Direction.SOUTH, 1)
b_col1_lig2 = Ligature(Direction.EAST, 2)
b_col1 = CollisionPoint(Position.TOP_LEFT, [b_col1_lig1, b_col1_lig2])

b_col2_lig1 = Ligature(Direction.SOUTH, 1)
b_col2_lig2 = Ligature(Direction.NORTH, 1)
b_col2_lig3 = Ligature(Direction.EAST, 2)
b_col2 = CollisionPoint(Position.CENTER_LEFT, [b_col2_lig1, b_col2_lig2, b_col2_lig3])

b_col3_lig1 = Ligature(Direction.SOUTH, 1)
b_col3_lig2 = Ligature(Direction.WEST, 2)
b_col3 = CollisionPoint(Position.TOP_RIGHT, [b_col3_lig1, b_col3_lig2])

b_col4_lig1 = Ligature(Direction.SOUTH, 1)
b_col4_lig2 = Ligature(Direction.NORTH, 1)
b_col4_lig3 = Ligature(Direction.WEST, 2)
b_col4 = CollisionPoint(Position.CENTER_RIGHT, [b_col4_lig1, b_col4_lig3])

b_col5_lig1 = Ligature(Direction.NORTH, 1)
b_col5_lig2 = Ligature(Direction.EAST, 2)
b_col5 = CollisionPoint(Position.BOTTOM_LEFT, [b_col5_lig1, b_col5_lig2])

b_col6_lig1 = Ligature(Direction.NORTH, 1)
b_col6_lig2 = Ligature(Direction.WEST, 2)
b_col6 = CollisionPoint(Position.BOTTOM_RIGHT, [b_col6_lig1, b_col6_lig2])

LETTER_B = Glyph([b_col2, b_col4, b_col5, b_col6])


c_col1_lig1 = Ligature(Direction.SOUTH, 2)
c_col1_lig2 = Ligature(Direction.EAST, 2)
c_col1 = CollisionPoint(Position.TOP_LEFT, [c_col1_lig1, c_col1_lig2])

c_col2_lig1 = Ligature(Direction.NORTH, 2)
c_col2_lig2 = Ligature(Direction.EAST, 2)
c_col2 = CollisionPoint(Position.BOTTOM_LEFT, [c_col2_lig1, c_col2_lig2])

LETTER_C = Glyph([c_col1, c_col2])


d_col1_lig1 = Ligature(Direction.EAST, 1)
d_col1_lig2 = Ligature(Direction.SOUTH, 2)
d_col1 = CollisionPoint(Position.TOP_LEFT, [d_col1_lig1, d_col1_lig2])

d_col2_lig1 = Ligature(Direction.EAST, 1)
d_col2_lig2 = Ligature(Direction.NORTH, 2)
d_col2 = CollisionPoint(Position.BOTTOM_LEFT, [d_col2_lig1, d_col2_lig2])

d_col3_lig1 = Ligature(Direction.WEST, 1)
d_col3_lig2 = Ligature(Direction.SOUTH_EAST, 1)
d_col3 = CollisionPoint(Position.TOP_CENTER, [d_col3_lig1, d_col3_lig2])

d_col4_lig1 = Ligature(Direction.WEST, 1)
d_col4_lig2 = Ligature(Direction.NORTH_EAST, 1)
d_col4 = CollisionPoint(Position.BOTTOM_CENTER, [d_col4_lig1, d_col4_lig2])

d_col5_lig1 = Ligature(Direction.SOUTH_WEST, 1)
d_col5_lig2 = Ligature(Direction.NORTH_WEST, 1)
d_col5 = CollisionPoint(Position.CENTER_RIGHT, [d_col5_lig1, d_col5_lig2])

LETTER_D = Glyph([d_col1, d_col2, d_col3, d_col4, d_col5])


e_col1_lig1 = Ligature(Direction.EAST, 2)
e_col1_lig2 = Ligature(Direction.SOUTH, 1)
e_col1 = CollisionPoint(Position.TOP_LEFT, [e_col1_lig1, e_col1_lig2])

e_col2_lig1 = Ligature(Direction.EAST, 2)
e_col2_lig2 = Ligature(Direction.NORTH, 1)
e_col2_lig3 = Ligature(Direction.SOUTH, 1)
e_col2 = CollisionPoint(Position.CENTER_LEFT, [e_col2_lig1, e_col2_lig2, e_col2_lig3])

e_col3_lig1 = Ligature(Direction.EAST, 2)
e_col3_lig2 = Ligature(Direction.NORTH, 1)
e_col3 = CollisionPoint(Position.BOTTOM_LEFT, [e_col3_lig1, e_col3_lig2])

LETTER_E = Glyph([e_col1, e_col2, e_col3])


f_col1_lig1 = Ligature(Direction.EAST, 2)
f_col1_lig2 = Ligature(Direction.SOUTH, 1)
f_col1 = CollisionPoint(Position.TOP_LEFT, [f_col1_lig1, f_col1_lig2])

f_col2_lig1 = Ligature(Direction.EAST, 1)
f_col2_lig2 = Ligature(Direction.NORTH, 1)
f_col2_lig3 = Ligature(Direction.SOUTH, 1)
f_col2 = CollisionPoint(Position.CENTER_LEFT, [f_col2_lig1, f_col2_lig2, f_col2_lig3])

LETTER_F = Glyph([f_col1, f_col2])


g_col1_lig1 = Ligature(Direction.EAST, 2)
g_col1_lig2 = Ligature(Direction.SOUTH, 2)
g_col1 = CollisionPoint(Position.TOP_LEFT, [g_col1_lig1, g_col1_lig2])

g_col2_lig1 = Ligature(Direction.EAST, 2)
g_col2_lig2 = Ligature(Direction.NORTH, 2)
g_col2 = CollisionPoint(Position.BOTTOM_LEFT, [g_col2_lig1, g_col2_lig2])

g_col3_lig1 = Ligature(Direction.WEST, 2)
g_col3_lig2 = Ligature(Direction.NORTH, 1)
g_col3 = CollisionPoint(Position.BOTTOM_RIGHT, [g_col3_lig1, g_col3_lig2])

g_col4_lig1 = Ligature(Direction.WEST, 1)
g_col4_lig2 = Ligature(Direction.SOUTH, 1)
g_col4 = CollisionPoint(Position.CENTER_RIGHT, [g_col4_lig1, g_col4_lig2])

LETTER_G = Glyph([g_col1, g_col2, g_col3, g_col4])


h_col1_lig1 = Ligature(Direction.EAST, 2)
h_col1_lig2 = Ligature(Direction.NORTH, 1)
h_col1_lig3 = Ligature(Direction.SOUTH, 1)
h_col1 = CollisionPoint(Position.CENTER_LEFT, [h_col1_lig1, h_col1_lig2, h_col1_lig3])

h_col2_lig1 = Ligature(Direction.WEST, 2)
h_col2_lig2 = Ligature(Direction.NORTH, 1)
h_col2_lig3 = Ligature(Direction.SOUTH, 1)
h_col2 = CollisionPoint(Position.CENTER_RIGHT, [h_col2_lig1, h_col2_lig2, h_col2_lig3])

LETTER_H = Glyph([h_col1, h_col2])


i_col1_lig1 = Ligature(Direction.WEST, 1)
i_col1_lig2 = Ligature(Direction.EAST, 1)
i_col1_lig3 = Ligature(Direction.SOUTH, 2)
i_col1 = CollisionPoint(Position.TOP_CENTER, [i_col1_lig1, i_col1_lig2, i_col1_lig3])

i_col2_lig1 = Ligature(Direction.WEST, 1)
i_col2_lig2 = Ligature(Direction.EAST, 1)
i_col2_lig3 = Ligature(Direction.NORTH, 2)
i_col2 = CollisionPoint(Position.BOTTOM_CENTER, [i_col2_lig1, i_col2_lig2, i_col2_lig3])

LETTER_I = Glyph([i_col1, i_col2])


j_col1_lig1 = Ligature(Direction.WEST, 1)
j_col1_lig2 = Ligature(Direction.EAST, 1)
j_col1_lig3 = Ligature(Direction.SOUTH, 2)
j_col1 = CollisionPoint(Position.TOP_CENTER, [j_col1_lig1, j_col1_lig2, j_col1_lig3])

j_col2_lig1 = Ligature(Direction.WEST, 2)
j_col2_lig2 = Ligature(Direction.NORTH, 2)
j_col2 = CollisionPoint(Position.BOTTOM_CENTER, [j_col2_lig1, j_col2_lig2])

LETTER_J = Glyph([j_col1, j_col2])


k_col1_lig1 = Ligature(Direction.NORTH, 1)
k_col1_lig2 = Ligature(Direction.SOUTH, 1)
k_col1_lig3 = Ligature(Direction.EAST, 1)
k_col1 = CollisionPoint(Position.CENTER_LEFT, [k_col1_lig1, k_col1_lig2, k_col1_lig3])

k_col2_lig1 = Ligature(Direction.NORTH_EAST, 1)
k_col2_lig2 = Ligature(Direction.SOUTH_EAST, 1)
k_col2_lig3 = Ligature(Direction.WEST, 1)
k_col2 = CollisionPoint(Position.CENTER, [k_col2_lig1, k_col2_lig2, k_col2_lig3])

LETTER_K = Glyph([k_col1, k_col2])


l_col1_lig1 = Ligature(Direction.NORTH, 2)
l_col1_lig2 = Ligature(Direction.EAST, 2)
l_col1 = CollisionPoint(Position.BOTTOM_LEFT, [l_col1_lig1, l_col1_lig2])

LETTER_L = Glyph([l_col1])


m_col1_lig1 = Ligature(Direction.SOUTH, 2)
m_col1_lig2 = Ligature(Direction.EAST, 1)
m_col1 = CollisionPoint(Position.TOP_LEFT, [m_col1_lig1, m_col1_lig2])

m_col2_lig1 = Ligature(Direction.SOUTH, 2)
m_col2_lig2 = Ligature(Direction.WEST, 1)
m_col2_lig3 = Ligature(Direction.EAST, 1)
m_col2 = CollisionPoint(Position.TOP_CENTER, [m_col2_lig1, m_col2_lig2, m_col2_lig3])

m_col3_lig1 = Ligature(Direction.SOUTH, 2)
m_col3_lig2 = Ligature(Direction.WEST, 1)
m_col3 = CollisionPoint(Position.TOP_RIGHT, [m_col3_lig1, m_col3_lig2])

LETTER_M = Glyph([m_col1, m_col2, m_col3])


n_col1_lig1 = Ligature(Direction.SOUTH, 2)
n_col1_lig2 = Ligature(Direction.EAST, 1)
n_col1 = CollisionPoint(Position.TOP_LEFT, [n_col1_lig1, n_col1_lig2])

n_col2_lig1 = Ligature(Direction.SOUTH, 2)
n_col2_lig2 = Ligature(Direction.WEST, 1)
n_col2 = CollisionPoint(Position.TOP_CENTER, [n_col2_lig1, n_col2_lig2])

n_col3_lig1 = Ligature(Direction.NORTH, 2)
n_col3_lig2 = Ligature(Direction.EAST, 1)
n_col3 = CollisionPoint(Position.BOTTOM_CENTER, [n_col3_lig1, n_col3_lig2])

n_col4_lig1 = Ligature(Direction.NORTH, 2)
n_col4_lig2 = Ligature(Direction.WEST, 1)
n_col4 = CollisionPoint(Position.BOTTOM_RIGHT, [n_col4_lig1, n_col4_lig2])

LETTER_N = Glyph([n_col1, n_col2, n_col3, n_col4])


o_col1_lig1 = Ligature(Direction.SOUTH, 2)
o_col1_lig2 = Ligature(Direction.EAST, 2)
o_col1 = CollisionPoint(Position.TOP_LEFT, [o_col1_lig1, o_col1_lig2])

o_col2_lig1 = Ligature(Direction.SOUTH, 2)
o_col2_lig2 = Ligature(Direction.WEST, 2)
o_col2 = CollisionPoint(Position.TOP_RIGHT, [o_col2_lig1, o_col2_lig2])

o_col3_lig1 = Ligature(Direction.NORTH, 2)
o_col3_lig2 = Ligature(Direction.EAST, 2)
o_col3 = CollisionPoint(Position.BOTTOM_LEFT, [o_col3_lig1, o_col3_lig2])

o_col4_lig1 = Ligature(Direction.NORTH, 2)
o_col4_lig2 = Ligature(Direction.WEST, 2)
o_col4 = CollisionPoint(Position.BOTTOM_RIGHT, [o_col4_lig1, o_col4_lig2])

LETTER_O = Glyph([o_col1, o_col2, o_col3, o_col4])


p_col1_lig1 = Ligature(Direction.SOUTH, 1)
p_col1_lig2 = Ligature(Direction.EAST, 2)
p_col1 = CollisionPoint(Position.TOP_LEFT, [p_col1_lig1, p_col1_lig2])

p_col2_lig1 = Ligature(Direction.SOUTH, 1)
p_col2_lig2 = Ligature(Direction.WEST, 2)
p_col2 = CollisionPoint(Position.TOP_RIGHT, [p_col2_lig1, p_col2_lig2])

p_col3_lig1 = Ligature(Direction.NORTH, 1)
p_col3_lig2 = Ligature(Direction.EAST, 2)
p_col3_lig3 = Ligature(Direction.SOUTH, 1)
p_col3 = CollisionPoint(Position.CENTER_LEFT, [p_col3_lig1, p_col3_lig2, p_col3_lig3])

p_col4_lig1 = Ligature(Direction.NORTH, 1)
p_col4_lig2 = Ligature(Direction.WEST, 2)
p_col4 = CollisionPoint(Position.CENTER_RIGHT, [p_col4_lig1, p_col4_lig2])

LETTER_P = Glyph([p_col1, p_col2, p_col3, p_col4])


q_col1_lig1 = Ligature(Direction.SOUTH, 1)
q_col1_lig2 = Ligature(Direction.EAST, 2)
q_col1 = CollisionPoint(Position.TOP_LEFT, [q_col1_lig1, q_col1_lig2])

q_col2_lig1 = Ligature(Direction.SOUTH, 1)
q_col2_lig2 = Ligature(Direction.WEST, 2)
q_col2 = CollisionPoint(Position.TOP_RIGHT, [q_col2_lig1, q_col2_lig2])

q_col3_lig1 = Ligature(Direction.NORTH, 1)
q_col3_lig2 = Ligature(Direction.EAST, 2)
q_col3 = CollisionPoint(Position.CENTER_LEFT, [q_col3_lig1, q_col3_lig2])

q_col4_lig1 = Ligature(Direction.NORTH, 1)
q_col4_lig2 = Ligature(Direction.WEST, 2)
q_col4_lig3 = Ligature(Direction.SOUTH, 1)
q_col4 = CollisionPoint(Position.CENTER_RIGHT, [q_col4_lig1, q_col4_lig2, q_col4_lig3])

LETTER_Q = Glyph([q_col1, q_col2, q_col3, q_col4])


r_col1_lig1 = Ligature(Direction.SOUTH, 2)
r_col1_lig2 = Ligature(Direction.EAST, 2)
r_col1 = CollisionPoint(Position.TOP_LEFT, [r_col1_lig1, r_col1_lig2])

LETTER_R = Glyph([r_col1])


s_col1_lig1 = Ligature(Direction.EAST, 2)
s_col1_lig2 = Ligature(Direction.SOUTH, 1)
s_col1 = CollisionPoint(Position.TOP_LEFT, [s_col1_lig1, s_col1_lig2])

s_col2_lig1 = Ligature(Direction.NORTH, 1)
s_col2_lig2 = Ligature(Direction.EAST, 2)
s_col2 = CollisionPoint(Position.CENTER_LEFT, [s_col2_lig1, s_col2_lig2])

s_col3_lig1 = Ligature(Direction.SOUTH, 1)
s_col3_lig2 = Ligature(Direction.WEST, 2)
s_col3 = CollisionPoint(Position.CENTER_RIGHT, [s_col3_lig1, s_col3_lig2])

s_col4_lig1 = Ligature(Direction.NORTH, 1)
s_col4_lig2 = Ligature(Direction.WEST, 2)
s_col4 = CollisionPoint(Position.BOTTOM_RIGHT, [s_col4_lig1, s_col4_lig2])

LETTER_S = Glyph([s_col1, s_col2, s_col3, s_col4])


t_col1_lig1 = Ligature(Direction.SOUTH, 2)
t_col1_lig2 = Ligature(Direction.EAST, 1)
t_col1_lig3 = Ligature(Direction.WEST, 1)
t_col1 = CollisionPoint(Position.TOP_CENTER, [t_col1_lig1, t_col1_lig2, t_col1_lig3])

LETTER_T = Glyph([t_col1])


u_col1_lig1 = Ligature(Direction.NORTH, 2)
u_col1_lig2 = Ligature(Direction.EAST, 1)
u_col1 = CollisionPoint(Position.BOTTOM_LEFT, [u_col1_lig1, u_col1_lig2])

u_col2_lig1 = Ligature(Direction.WEST, 1)
u_col2_lig2 = Ligature(Direction.NORTH, 2)
u_col2_lig3 = Ligature(Direction.EAST, 1)
u_col2 = CollisionPoint(Position.BOTTOM_CENTER, [u_col2_lig1, u_col2_lig2, u_col2_lig3])

LETTER_U = Glyph([u_col1, u_col2])


v_col1_lig1 = Ligature(Direction.NORTH_EAST, 1)
v_col1_lig2 = Ligature(Direction.NORTH_WEST, 1)
v_col1 = CollisionPoint(Position.BOTTOM_CENTER, [v_col1_lig1, v_col1_lig2])

v_col2_lig1 = Ligature(Direction.SOUTH_EAST, 1)
v_col2_lig2 = Ligature(Direction.NORTH, 1)
v_col2 = CollisionPoint(Position.CENTER_LEFT, [v_col2_lig1, v_col2_lig2])

v_col3_lig1 = Ligature(Direction.SOUTH_WEST, 1)
v_col3_lig2 = Ligature(Direction.NORTH, 1)
v_col3 = CollisionPoint(Position.CENTER_RIGHT, [v_col3_lig1, v_col3_lig2])

LETTER_V = Glyph([v_col1, v_col2, v_col3])


w_col1_lig1 = Ligature(Direction.NORTH, 2)
w_col1_lig2 = Ligature(Direction.EAST, 1)
w_col1 = CollisionPoint(Position.BOTTOM_LEFT, [w_col1_lig1, w_col1_lig2])

w_col2_lig1 = Ligature(Direction.WEST, 1)
w_col2_lig2 = Ligature(Direction.NORTH, 1)
w_col2_lig3 = Ligature(Direction.EAST, 1)
w_col2 = CollisionPoint(Position.BOTTOM_CENTER, [w_col2_lig1, w_col2_lig2, w_col2_lig3])

w_col3_lig1 = Ligature(Direction.NORTH, 2)
w_col3_lig2 = Ligature(Direction.WEST, 1)
w_col3 = CollisionPoint(Position.BOTTOM_RIGHT, [w_col3_lig1, w_col3_lig2])

LETTER_W = Glyph([w_col1, w_col2, w_col3])


x_col1_lig1 = Ligature(Direction.NORTH_EAST, 1)
x_col1_lig2 = Ligature(Direction.NORTH_WEST, 1)
x_col1_lig3 = Ligature(Direction.SOUTH_WEST, 1)
x_col1_lig4 = Ligature(Direction.SOUTH_EAST, 1)
x_col1 = CollisionPoint(Position.CENTER, [x_col1_lig1, x_col1_lig2, x_col1_lig3, x_col1_lig4])

LETTER_X = Glyph([x_col1])


y_col1_lig1 = Ligature(Direction.NORTH, 1)
y_col1_lig2 = Ligature(Direction.EAST, 2)
y_col1 = CollisionPoint(Position.CENTER_LEFT, [y_col1_lig1, y_col1_lig2])

y_col2_lig1 = Ligature(Direction.NORTH, 1)
y_col2_lig2 = Ligature(Direction.SOUTH, 1)
y_col2_lig3 = Ligature(Direction.WEST, 2)
y_col2 = CollisionPoint(Position.CENTER_RIGHT, [y_col2_lig1, y_col2_lig2, y_col2_lig3])

y_col3_lig1 = Ligature(Direction.NORTH, 1)
y_col3_lig2 = Ligature(Direction.WEST, 2)
y_col3 = CollisionPoint(Position.BOTTOM_RIGHT, [y_col3_lig1, y_col3_lig2])

LETTER_Y = Glyph([y_col1, y_col2, y_col3])


z_col1_lig1 = Ligature(Direction.WEST, 2)
z_col1_lig2 = Ligature(Direction.SOUTH, 1)
z_col1 = CollisionPoint(Position.TOP_RIGHT, [z_col1_lig1, z_col1_lig2])

z_col2_lig1 = Ligature(Direction.NORTH, 1)
z_col2_lig2 = Ligature(Direction.WEST, 2)
z_col2 = CollisionPoint(Position.CENTER_RIGHT, [z_col2_lig1, z_col2_lig2])

z_col3_lig1 = Ligature(Direction.SOUTH, 1)
z_col3_lig2 = Ligature(Direction.EAST, 2)
z_col3 = CollisionPoint(Position.CENTER_LEFT, [z_col3_lig1, z_col3_lig2])

z_col4_lig1 = Ligature(Direction.NORTH, 1)
z_col4_lig2 = Ligature(Direction.EAST, 2)
z_col4 = CollisionPoint(Position.BOTTOM_LEFT, [z_col4_lig1, z_col4_lig2])

LETTER_Z = Glyph([z_col1, z_col2, z_col3, z_col4])

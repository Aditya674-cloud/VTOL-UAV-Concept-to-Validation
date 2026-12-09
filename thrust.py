import math
m = float(input("enter takeoff weight in kg"))
g = 9.81
p = 1.225
ct = float(input("enter obtained thrust coeffiecient"))
n = int(input("enter number of rotors"))
ns = int(input("enter rotational speed in revoution per second"))
d = float(input("enter rotor or propeller diameter in meters"))
Sf = float(input("enter safety factor"))
figure_of_merit = fm = float(input("enter figure of merit"))
motor_or_esc_effi = eta = float(input("enter motor or ecs efficiency"))

w = "is the weight"
w = m*g
print(f"the weight is {w} newton ")

T_total = "design thrust with safety factor"
T_total = w*Sf
print(f"the total thrust with safety factor is{T_total} newton")

T_motor = "perlift motor"
T_motor = T_total/n
print(f"the per lift for each motor is {T_motor} newton")

t = "to find out thrust"
t = ct*p*ns**2*d**4

T_max = "maximum thrust"
T_max = t*n
print(f"the maximum thrust is {T_max} newton")

twr = "thrust to weight ratio"
twr = T_max/w
print(f"the thrust to weight ratio is {twr}")

r = "rotor radius in meters"
r = d/2
print(f"the rotor radius is {r} meters")

a = "disk area per rotor"
a = 3.14*r**2
print(f"the disk area per rotor is{a} meter square")

dl = "disk loading"
dl = T_motor/a
print(f"the disk loading is {dl} newton per meter square")

p_ideal = "ideal hover power per motor"
p_ideal = math.sqrt(T_motor/(2*p*a))
print(f"the ideal hover power per motor is{p_ideal} watt ")

p_real = "real power corrected by figure of merits"
p_real = p_ideal/fm
print(f"the real hover power per motor is {p_real} watt")

p_elec = "electrical input power"
p_elec = p_real/eta
print(f"the electric input power per motor is {p_elec} watt")

t_hover = "total hover power"
t_hover = n*p_elec
print(f"the total hover power per motor is {t_hover} watt")


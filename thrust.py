import math

m = float(input("Enter takeoff mass (kg): "))
g = 9.81
rho = float(input("Enter air density (kg/m^3), e.g. 1.225: "))
ct = float(input("Enter thrust coefficient C_T: "))
n = int(input("Enter number of lift rotors: "))
n_rps = float(input("Enter rotational speed (rev/s): "))
d = float(input("Enter propeller diameter (m): "))
sf = float(input("Enter safety factor: "))
fm = float(input("Enter figure of merit: "))
eta = float(input("Enter motor/ESC efficiency: "))

# Weight and thrust
W = m * g
T_total = W * sf
T_motor = T_total / n

# Maximum thrust the prop can produce
T_motor_max = ct * rho * n_rps**2 * d**4
T_max = T_motor_max * n
twr = T_max / W

# Rotor geometry
r = d / 2
A = math.pi * r**2
dl = T_motor / A

# Hover power
P_ideal = math.sqrt(T_motor**3 / (2 * rho * A))
P_real = P_ideal / fm
P_elec = P_real / eta
P_hover_total = P_elec * n

print(f"Weight: {W:.2f} N")
print(f"Total thrust with safety factor: {T_total:.2f} N")
print(f"Thrust per lift motor (required): {T_motor:.2f} N")
print(f"Maximum thrust per motor: {T_motor_max:.2f} N")
print(f"Total maximum thrust: {T_max:.2f} N")
print(f"Thrust-to-weight ratio: {twr:.2f}")
print(f"Rotor radius: {r:.3f} m")
print(f"Disk area per rotor: {A:.4f} m^2")
print(f"Disk loading: {dl:.2f} N/m^2")
print(f"Ideal hover power per rotor: {P_ideal:.2f} W")
print(f"Real hover power per rotor: {P_real:.2f} W")
print(f"Electrical input power per rotor: {P_elec:.2f} W")
print(f"Total hover electrical power (all rotors): {P_hover_total:.2f} W")

t_hover = "total hover power"
t_hover = n*p_elec
print(f"the total hover power per motor is {t_hover} watt")


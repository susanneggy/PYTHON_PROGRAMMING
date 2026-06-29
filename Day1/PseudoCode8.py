#Number of two wheelers and four wheelers in a mall with 200 vehicles and 540 wheels
total_vehicles = 200
total_wheels = 540

four_wheelers = (total_wheels - 2 * total_vehicles) // 2
two_wheelers = total_vehicles - four_wheelers

print("Two-wheelers:", two_wheelers)
print("Four-wheelers:", four_wheelers)
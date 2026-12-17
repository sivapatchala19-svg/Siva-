n1 = input("Enter name 1: ")
p1 = int(input("Enter price 1: "))
q1 = int(input("Enter quantity 1: "))

n2 = input("Enter name 2: ")
p2 = int(input("Enter price 2: "))
q2 = int(input("Enter quantity 2: "))

n3 = input("Enter name 3: ")
p3 = int(input("Enter price 3: "))
q3 = int(input("Enter quantity 3: "))

sub_total = (p1 * q1) + (p2 * q2) + (p3 * q3)

gst = sub_total * 0.18

total = sub_total + gst

print(f"{n1}: Quantity {q1}, Price {p1}")
print(f"{n2}: Quantity {q2}, Price {p2}")
print(f"{n3}: Quantity {q3}, Price {p3}")

print("Subtotal:", sub_total)
print("GST (18%):", gst)
print("Total Amount:", total)

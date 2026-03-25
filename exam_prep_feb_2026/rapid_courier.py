from collections import deque

packages = [int(p) for p in input().split(' ')]
couriers = deque([int(c) for c in input().split(' ')])

total_weight_delivered = 0

while couriers and packages:
    package = packages.pop()
    courier_capacity = couriers.popleft()

    if courier_capacity >= package:
        total_weight_delivered += package
        courier_capacity -= (2* package)
        if courier_capacity > 0:
            couriers.append(courier_capacity)

    else:
        total_weight_delivered += courier_capacity
        package -= courier_capacity
        packages.append(package)


print(f"Total weight: {total_weight_delivered} kg")

if not couriers and not packages:
    print("Congratulations, all packages were delivered successfully by the couriers today.")
elif packages and not couriers:
    print(f"Unfortunately, there are no more available couriers to deliver the following packages: {', '.join(map(str, packages))}")
else:
    print(f"Couriers are still on duty: {', '.join(map(str, couriers))} but there are no more packages to deliver.")
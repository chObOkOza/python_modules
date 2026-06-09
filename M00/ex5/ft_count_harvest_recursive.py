def ft_count_harvest_recursive(max_days=None, day=1):
    if max_days is None:
        max_days = int(input("Days until harvest: "))
    if day > max_days:
        return
    print(f"Day {day}")
    ft_count_harvest_recursive(max_days, day + 1)

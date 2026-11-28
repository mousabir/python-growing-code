def helper_recursive(i, harvest):
    if harvest < 1:
        return
    print(f"Day {i}")
    if i < harvest:
        helper_recursive(i + 1, harvest)


def ft_count_harvest_recursive():
    harvest = int(input("Days until harvest: "))
    helper_recursive(1, harvest)
    print("Harvest time!")

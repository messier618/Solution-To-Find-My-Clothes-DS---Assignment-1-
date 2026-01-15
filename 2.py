def pack_luggage(items):
    heavy = []
    daily = []
    delicate = []

    for item, item_type in items:
        if item_type == "heavy":
            heavy.append(item)
        elif item_type == "daily":
            daily.append(item)
        else:
            delicate.append(item)

    luggage_bag = []

    # bottom layer – heavy clothes
    luggage_bag.extend(heavy)

    # mid layer – daily use clothes
    luggage_bag.extend(daily)

    # upper layer – delicate clothes
    luggage_bag.extend(delicate)

    return luggage_bag
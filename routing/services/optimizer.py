def cheapest_fuel_stops(total_distance_miles,candidates,max_range_miles=500,mpg=10):
    positions=[0.0]+[c["distance_from_start_miles"] for c in candidates]+[total_distance_miles]
    prices=[0.0]+[c["price_per_gallon"] for c in candidates]+[0.0]
    n=len(positions)
    best_cost=[float("inf")]*n
    best_cost[0]=0.0
    came_from=[None]*n
    for i in range(n):
        if best_cost[i]==float("inf"):
            continue
        for j in range(i+1,n):
            leg_miles=positions[j]-positions[i]
            if leg_miles>max_range_miles:
                break
            gallons=leg_miles/mpg
            cost=best_cost[i]+prices[i]*gallons
            if cost<best_cost[j]:
                best_cost[j]=cost
                came_from[j]=i
    finish=n-1
    if best_cost[finish]==float("inf"):
        raise ValueError("No sequence of stations bridges this route within range.")
    path=[]
    node=finish
    while node is not None:
        path.append(node)
        node=came_from[node]
    path.reverse()
    stop_indices=path[1:-1]
    stops=[candidates[i-1] for i in stop_indices]
    return stops,best_cost[finish]
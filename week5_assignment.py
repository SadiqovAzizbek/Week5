def add_racer(racers, lap_times, new_racer, new_time):
    racers.append(new_racer)
    lap_times.append(new_time)

def disqualify_racer(racers, lap_times, racer_to_disqualify):
    for i in range(len(racers)):
        if racers[i] == racer_to_disqualify:
            racers.pop(i)
            lap_times.pop(i)
            return True
    return False

def get_fastest_laps(racers, lap_times, count):
    racers_copy = racers[:]
    times_copy = lap_times[:]
    fastest_racers = []
    for i in range(count):
        if not times_copy:
            break
        lowest_index = 0
        for j in range(1, len(times_copy)):
            if times_copy[j] < times_copy[lowest_index]:
                lowest_index = j
        fastest_racers.append(racers_copy[lowest_index])
        racers_copy.pop(lowest_index)
        times_copy.pop(lowest_index)
    return fastest_racers

def manage_race_results(initial_racers, initial_times, new_racer_data, racer_to_disqualify, top_count):
    racers_copy = initial_racers[:]
    times_copy = initial_times[:]
    add_racer(racers_copy, times_copy, new_racer_data[0], new_racer_data[1])
    disqualify_racer(racers_copy, times_copy, racer_to_disqualify)
    fastest_racer_names = get_fastest_laps(racers_copy, times_copy, top_count)
    return racers_copy, fastest_racer_names

racers = ["Axel", "Blaze", "Cruz", "Dash", "Echo"]
times = [95.42, 94.88, 96.10, 95.90, 94.99]
new_racer = ["Fang", 94.50]
disqualify_name = "Dash"
count = 3

final_racers, fastest_list = manage_race_results(racers, times, new_racer, disqualify_name, count)
print(f"# For Test Case 1, the variables should hold:")
print("Final racers:", final_racers)
print("Fastest list:", fastest_list)

def find_lis_length(sequence, index, prev_value):
    if index >= len(sequence):
        return 0
    
    not_take = find_lis_length(sequence, index + 1, prev_value)
    take = 0
    if prev_value is None or sequence[index] > prev_value:
        take = 1 + find_lis_length(sequence, index + 1, sequence[index])
    return max(take, not_take)


def find_all_lis_paths(sequence, index, prev_value, current_path, target_length): 
    if target_length == 0:
        return [current_path[:]]    
    if index >= len(sequence):
        return []
    all_paths = []
     
    for i in range(index, len(sequence)): 
        if prev_value is None or sequence[i] > prev_value: 
            current_path.append(sequence[i]) 
            paths = find_all_lis_paths(sequence, i + 1, sequence[i], current_path, target_length - 1)
            all_paths.extend(paths) 
            current_path.pop() 
    return all_paths

sequence = [4, 1, 13, 7, 0, 2, 8, 11, 3] 
print(f"Sequence: {sequence}")
max_lis = find_lis_length(sequence, 0, None) 
print(f"Panjang LIS maksimum: {max_lis}")
 
all_paths = find_all_lis_paths(sequence, 0, None, [], max_lis)

print(f"Semua subsequence dengan panjang maksimum ({len(all_paths)} path):")
for i, path in enumerate(all_paths, 1):
    print(f"{i}. {path}")
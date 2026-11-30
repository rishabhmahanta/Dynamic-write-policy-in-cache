def read_stats_from_file(stat_file):
    stats = {}
    with open(stat_file, 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
            	continue
            line= line.split()
            if(len(line))<2:
            	print("length less than 2")
            	continue
            if not line[1].isalpha():
            	stats[line[0]] = float(line[1])
    return stats



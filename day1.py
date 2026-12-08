from operator import itemgetter


input_freq = dict()

with open("inputDay1.txt", "r") as input_file:
    for line in input_file:
        int_value = int(line.strip())
        if int_value in input_freq:
            input_freq[int_value] += 1
        else: 
            input_freq[int_value] = 1

freq_list = sorted(input_freq.items(), key=itemgetter(1), reverse= True)
print(freq_list[0][0] * freq_list[1][0] * freq_list[2][0])
print(freq_list[-1][0] * freq_list[-2][0] * freq_list[-3][0])
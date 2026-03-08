import numpy as np
from gnuradio import gr
from collections import deque
import os

cwd = os.getcwd()
print(cwd)

new_data = list()

with open(cwd+'/python/heart.gif', 'rb') as fd:
    cur_data = fd.read()
    print(type(cur_data))
    print(len(cur_data))
    for i in range(len(cur_data)):
        print(type(cur_data[i]), end=' ')
        new_data.append(cur_data[i])


    #new_data = ''.join(format(char, '08b') for char in cur_data)
    print(cur_data)
    print("---")
    with open('AmiAmi.gif', 'ab') as fd:

        fd.write(bytes(new_data))

    #print(new_data)




# sens = 0.7
# psuedo_sps = 3


# preambleBig = deque([0, 0, 0, 0, 0, 0, 0, -1, -1, -1, 1, 1, 1, 1, 1, 1, 1])  # buffer twice the size of preamble to fix time offset
# preamble = np.array([-1]*psuedo_sps)

# for i in range(10):
#     corr = np.correlate(list(preambleBig)[i*psuedo_sps:(i+2)*psuedo_sps], preamble, mode='valid') / psuedo_sps
#     print(list(preambleBig)[i*psuedo_sps:(i+2)*psuedo_sps])
#     print(preamble)
#     print(corr)
#     print("---")


# que = deque([1, -1, -1, 1, 1, -1, 1, -1, -1, 1, -1, -1, 1, 1, -1, 1, -1, -1, 1, -1, -1, 1, -1, -1])

# bits_map = np.array([[1, -1, -1], [1, 1, -1], [0, 0, 0]])  #symbols for bit 0 and bit 1 and bit 2 (which means no info sent)
# #average and apply sensetivity threshold
# samps = np.array(que)
# samps = np.reshape(samps, [8, 3, psuedo_sps])
# samps = np.mean(samps, axis=2)
# samps = np.sign(samps) * (np.abs(samps) > sens)

# bits = []
# for bit_idx in range(8):
#     if list(samps[bit_idx]) == [1, -1, -1]:
#         bits.append(0)
#     elif list(samps[bit_idx]) == [1, 1, -1]:
#         bits.append(1)
#     else:
#         bits.append(2)
#         #TODO exit safely, 0 means no info is sent anymore

# bin_str = ''.join(str(bit) for bit in bits)
# dec_val = int(bin_str, 2)
# ch = chr(dec_val)

# print(samps)
# print(bits)
# print(bin_str)
# print(dec_val)
# print(ch)
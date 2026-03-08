# import numpy as np
# from gnuradio import gr
# from collections import deque

# text = "Hi there"
# outQ = deque()

# tst_bin = ascii_bin = [ord(char) for char in text]
# print(tst_bin)
# print(format(72, '08b'))
# print("---")
# ascii_bin = ''.join(format(ord(char), '08b') for char in text)
# psuedo_sps = 1

# high = [1]
# low = [-1]
# preamble = low * psuedo_sps
# outQ.extend(preamble)

# for bit in ascii_bin:
#     if bit == '0':
#         outQ.extend(high*psuedo_sps)
#         outQ.extend(low*psuedo_sps*2)
#     if bit == '1':
#         outQ.extend(high*psuedo_sps*2)
#         outQ.extend(low*psuedo_sps)

# print(outQ)
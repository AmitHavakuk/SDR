#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Copyright 2026 Amit&Mooore.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#


import numpy as np
from gnuradio import gr
from collections import deque

class Data2Bits(gr.sync_block):
    """
    docstring for block Data2Bits
    """
    def __init__(self, data, t_sec, fs):
        gr.sync_block.__init__(self,
            name="Data2Bits",
            in_sig=None,
            out_sig=[np.float32, ])
        self._data = data
        self._t_sec = t_sec
        self._fs = fs
        self._outQ = deque()
        self.enqueue_from_string()

    def enqueue_from_string(self):
        #ascii_bin = ''.join(format(ord(char), '08b') for char in self._data)
        #print(ascii_bin)
        #print("---")
        with open(self._data, 'rb') as fd:
            print("File Opened Successfully")
            ascii_data = fd.read()

            ascii_bin = ''.join(format(dec_val, '08b') for dec_val in ascii_data)
            psuedo_sps = int(self._fs * self._t_sec)
            
            high = [1]
            low = [-1]

            #enqueue preamble (those 2 lines below)
            preamble = low * psuedo_sps
            self._outQ.extend(preamble)
            #enqueue message
            for bit in ascii_bin:
                if bit == '0':
                    self._outQ.extend(high*psuedo_sps)
                    self._outQ.extend(low*psuedo_sps*2)
                if bit == '1':
                    self._outQ.extend(high*psuedo_sps*2)
                    self._outQ.extend(low*psuedo_sps)
        

    def work(self, input_items, output_items):
        out = output_items[0]
        out_len = len(output_items[0])
        # <+signal processing here+>
        for i in range(out_len):
            if len(self._outQ) == 0:
                return -1
                #ut[i] = 0
            else:
                out[i] = self._outQ.popleft()
        return out_len

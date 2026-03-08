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

class Bits2Data(gr.sync_block):
    """
    docstring for block Bits2Data
    """
    def __init__(self, t_sec, fs, sens, timeout):
        gr.sync_block.__init__(self,
            name="Bits2Data",
            in_sig=[np.float32, ],
            out_sig=None)
        self._t_sec = t_sec
        self._fs = fs
        self._sens = sens
        self._timeout = timeout
        self._curChar = deque()  # buffer for all samples for 1 character
        self._mode = 0 # 0 when inside garbage. 1 when inside message. 2 when inside preamble.
        self._inBuf = deque()  # buffer for all sps copies of a sample
        psuedo_sps = int(self._fs * self._t_sec)
        self._sps_counter = 0
        self._preambleBig = deque([0]*2*psuedo_sps)  # buffer twice the size of preamble to fix time offset
        self._preamble = np.array([-1]*psuedo_sps)
        self._timer = 0
        self._dec_bytes = list()

    def samps_to_char(self):
        psuedo_sps = int(self._fs * self._t_sec)
        samps = np.array(self._curChar)

        #average and apply sensetivity threshold
        samps = np.reshape(samps, [8, 3, psuedo_sps]) # 8 bit per char, 3 "symbols" per bit
        samps = np.mean(samps, axis=2)
        samps = np.sign(samps) * (np.abs(samps) > self._sens)

        bits = []
        for bit_idx in range(8):
            bit = samps[bit_idx][1] > 0  # compare middle bit only as edges are same for 1 1 -1 and 1 -1 -1
            bits.append(int(bit))

        bin_str = ''.join(str(bit) for bit in bits)
        dec_val = int(bin_str, 2)
        #ch = chr(dec_val)
        return dec_val

    def work(self, input_items, output_items):
        in0 = input_items[0]
        in_L = len(in0)
        psuedo_sps = int(self._fs * self._t_sec)
        samps_per_char = psuedo_sps * 3 * 8  # 8 bit per char, 3 "symbols" per bit

        # <+signal processing here+>
        for i in range(in_L):

            #tick timer
            self._timer += 1/self._fs
            
            #mode = 0 current garbage, look for preamble
            if self._mode == 0:
                self._preambleBig.append(in0[i])
                self._sps_counter += 1
                self._preambleBig.popleft()
                #once every sps, calculate correlations
                if self._sps_counter == psuedo_sps:
                    self._sps_counter = 0
                    corr = np.convolve(self._preambleBig, self._preamble, mode='valid') / psuedo_sps
                    time_idx = np.argmax(corr)  # time offset
                    time_val = np.max(corr)  

                    if time_val > self._sens and time_idx < psuedo_sps:
                        self._timer = 0
                        print("preamble detected: ", end='')
                        self._inBuf.extend(list(self._preambleBig)[time_idx+psuedo_sps:])
                        self._preambleBig.clear()
                        self._preambleBig = deque([0]*2*psuedo_sps)
                        self._mode = 1
            #build current character buffer
            else:
                self._inBuf.append(in0[i])

            #after preamble detected, try decoding letters if possible
            if len(self._inBuf) == psuedo_sps: 
                #check for timeout
                if (self._timer > self._timeout) and (self._mode != 0): # and (self._mode != 0):
                    with open('AmiAmi.gif', 'ab') as fd:
                        fd.write(bytes(self._dec_bytes))
                    self._inBuf.clear()
                    self._curChar.clear()
                    self._mode = 0
                    print()
                    continue

                val = np.mean(np.array(self._inBuf))
                avg_samp = np.sign(val) * (np.abs(val) > self._sens)  # round to 1 or -1 or 0
                #reset timer if something received
                if avg_samp != 0:
                    self._timer = 0
     
                #mode = 1 current preamble, look for message
                if self._mode == 1 and avg_samp == 1:  # all messages start at 1
                    self._mode = 2
                    
                #mode = 2 current message, look for noise  
                if self._mode == 2:
                    self._curChar.extend(self._inBuf)
                    #buffer full: print character + reset buffer
                    if len(self._curChar) == samps_per_char:  
                        ch = self.samps_to_char()  # actually, its decimal value of the char
                        self._curChar.clear()
                        print(ch, end=' ')
                        self._dec_bytes.append(ch)
                        
                self._inBuf.clear()
                
        return in_L

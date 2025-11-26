import pynbody
import matplotlib.pyplot as plt
import numpy as np
import argparse
import pathlib

parser =  argparse.ArgumentParser(description = 'plots and compares the histograms of the density and temperature of two snapshots')
parser.add_argument('snapshot1', help = 'fist snapshot to plot')
parser.add_argument('snapshot2', help = 'second snapshot to plot')
#parser.add_argument('--plot1_name', dest = 'plot1_name') #action = 'store_true', help = 'the name of your first snapshot')
#parser.add_argument('--plot2_name', dest = 'plot2_name') #action = 'store_true', help = 'the name of your second snapshot')
args = parser.parse_args()

#define snapshots
s = pynbody.load(args.snapshot1)
v = pynbody.load(args.snapshot2)

#set plot
fig, ax = plt.subplots(1, 2, figsize = (10, 6))
ax[0].set_title('Density')
ax[1].set_title('Temperature')
n_bins = 100

#optional to add names
#args.plot1_name = 'name_1'
#args.plot2_name = 'name_2'
#if args.plot1_name:
    #args.plot1_name = 'name_1'
#else:
    #'name_1' == 'None'
#if args.plot2_name:
    #args.plot2_name = 'name_2'
#else:
    #'name_2' == 'None'

ax[1].hist(np.log10(s.g['temp']), n_bins, histtype='step', color = 'r', label = '1st snapshot')
ax[0].hist(np.log10(s.g['rho']), n_bins, histtype='step', color = 'k', label = '1st snapshot')
ax[1].set_yscale('log')
ax[0].set_yscale('log')
ax[1].hist(np.log10(v.g['temp']), n_bins, histtype='step', label = '2nd snapshot')
ax[0].hist(np.log10(v.g['rho']), n_bins, histtype='step', color = 'm', label = '2nd snapshot')
ax[1].set_yscale('log')
ax[0].set_yscale('log')
ax[1].set_xlabel('K')
ax[0].set_xlabel('Msol/kpc^3')

ax[1].legend(loc='upper left')
ax[0].legend(loc='upper left')

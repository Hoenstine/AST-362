"""
                Gabe Hoenstine
                  11/10/26
                  
This code utilizes timeseries data from the HARPS-N telescope. Alllowing us to use the RV's 
            to create periodgrams and correlation plots. 
    The time window i was assigned spans 59800 BJD to 59900 BJD
            

    
"""

import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import spearmanr
from astropy.timeseries import LombScargle
import numpy as np
from scipy.optimize import curve_fit


df = pd.read_csv('')

################################ PLOT RV VS BJD #####################################

'''
fig, ax = plt.subplots()

ax.errorbar(BJD, Rv, yerr=Rv_err, fmt='o', capsize=4)
ax.set_title('RV VS BJD')
ax.set_xlabel('BJD (Time)')
ax.set_ylabel('RV (km/s)')

'''


spearman = spearmanr( Rv , min_airmass['bis_span'])

r_value = spearman.statistic
p_value = spearman.pvalue

fig, ax = plt.subplots()

ax.errorbar(Rv, min_airmass['bis_span'], yerr=min_airmass['bis_span_err'],
            fmt='o', capsize=4, label=f'R value ={(r_value):.2}\n P value ={(p_value):.2e}')
#ax.scatter(Rv, min_airmass['bis_span'])
ax.axes.xaxis.set_ticks([])
ax.axes.yaxis.set_ticks([])
ax.set_title('Correlation Plot Bis_Span Vs Rv')
ax.set_xlabel('RV (km/s) ')
ax.set_ylabel('Bis_span (km/s)')
ax.legend()



min_airmass['CCF'] = min_airmass['contrast'] * min_airmass['fwhm']

min_airmass['ccf_err'] = min_airmass['CCF'] * ((  (min_airmass['contrast_err'] / min_airmass['contrast'])**2 
                                                +  (min_airmass['fwhm_err'] / min_airmass['fwhm'])**2 )**.5)

min_airmass['window_function'] = 1

indicators = ['smw', 'bis_span', 'fwhm', 'contrast', 'rhk', 'CCF']
indicators_unit = ['smw', 'bis_span (km/s)', 'fwhm (km/s)', 'contrast (%)', 'rhk (dex)', 'CCF (km/s)']
indicators_err = ['smw_err', 'bis_span_err', 'fwhm_err', 'contrast_err', 'rhk_err', 'ccf_err']

fig, axes = plt.subplots(len(indicators), 1, figsize=(6,20))

for i in range(len(indicators)):
    ax = axes[i]
    
    
    spearman = spearmanr( Rv , min_airmass[indicators[i]])

    r_value = spearman.statistic
    p_value = spearman.pvalue

    ax.errorbar(Rv, 
                min_airmass[indicators[i]],
                yerr=min_airmass[indicators_err[i]],
                fmt='o', capsize=4, 
                label=f'R value ={(r_value):.2}\n P value ={(p_value):.2e}')

    ax.set_xlabel('RV (km/s) ')
    ax.set_ylabel(indicators_unit[i])
    ax.legend()
    ax.set_title("Activity Indicator Correlation")
    print(indicators[i],r_value)


plt.tight_layout()
plt.legend()
plt.show()


##################################### PGRAM  ##################################### 



baseline= tmax - tmin

min_freq = 1 / baseline

max_freq = 1 / 2
t = min_airmass['bjd']
val = ['rv', 'contrast','window_function' ]
val_label = ['Rv (km/s)', 'Contrast(%)','Window_function' ]
dy = 1
fig, axes = plt.subplots(len(val), 1)

for i in range(len(val)):
    y = min_airmass[val[i]].values
    
    
    
    ax = axes[i]
    
    ls = LombScargle(t, y, dy)
    frequency, power = ls.autopower(minimum_frequency=min_freq, maximum_frequency=max_freq)
#    frequency, power = LombScargle(t, y, dy).autopower(minimum_frequency=min_freq, maximum_frequency=max_freq)
    
    ls_arr = pd.DataFrame({'frequency': frequency, 'power': power})
    
    period = 1 / frequency
    
    faprate = .01
    fap = ls.false_alarm_level(faprate)
    
    
    peak_idx = ls_arr['power'].idxmax()
    
    peak_freq = ls_arr.loc[peak_idx, 'frequency']
    peak = ls_arr.groupby(['frequency'])['power'].idxmax()
    ax.plot(frequency,power)
    
    ax.set_ylabel(val_label[i])
    ax.axhline(fap, linestyle='--', color='red', label='FAP = 1% level', lw=1)
    ax.axvline(peak_freq, linestyle='--', color='green', label='Strongest Peak',lw=1)
\
    if i == 0:
        ax.set_title('GLS Periodograms')
        ax.axes.xaxis.set_ticks([])
        
    if i == 1:
        
        ax.axes.xaxis.set_ticks([])        
    if i == 2:
        ax.set_xlabel('Frequency ')
        ax.axes.xaxis.set_ticks([.034, .1, .2, .3, .4, .5]) 
        
    
    x = 'frequency'
        
    def freq_to_period(x):
       return  1 / x
        
    #ax2 = ax.secondary_xaxis('top', functions = (freq_to_period, freq_to_period))
   
    #ax2.set_xlim(ax.get_xlim())
    #ax2.set_xticks([29.4, 10, 5, 3.3, 2.5,2 ])
#    ax2.tick_params(axis='x', which='major')

    
    if i == 0:
#        ax2.set_xlabel('Period (days)')
        ax.axes.xaxis.set_ticks([])
    if i == 1:
        
        ax.axes.xaxis.set_ticks([])        
    if i == 2:
        ax.set_xlabel('Frequency ')


plt.tight_layout()
plt.legend()
plt.show()


        





import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import random

np.random.seed(12)

#Simulation Framework
number_of_days = 10000

#Panel and Temperature Info
panel_area = 1.6#m^2
base_efficiency = 0.20
temp_coefficient = 0.004#/1C
reference_temp = 25#C

#Irradiance (G)
mean_g = 800
std_dev_g = 150
size_g  = 10000
#Temperature (T)
mean_d = 30
std_dev_d = 5
size_d  = 10000

#Visuals
blue='#03045E'
orange='#CC5500'
white='#FFFFFF'

G = np.random.normal([mean_g], [std_dev_g], [size_g]) #G IS IRRADIANCE IDK WHY
T = np.random.normal([mean_d], [std_dev_d], [size_d]) #TEMP
converted_light = base_efficiency * (1 - temp_coefficient * (T - reference_temp)) #panel efficiency peaks around 25 degrees celsius

power = panel_area * G * converted_light
mean_p = np.mean(power)
tenth_p = np.percentile(power, 10) #10th percentile
ninety_p = np.percentile(power, 90) #90th percentile

#visualization
bins = 75
counts, bin_edges = np.histogram(power, bins=bins)
bin_centers = (bin_edges(1) + bin_edges(1) /2)
bin_width = bin_edges(1) - bin_edges(0)
fig, ax = plt.subplots(figsize=(12, 8))
frames = 100
bars = plt.bar(bin_edges[:-1], counts, width=bin_width,
               bottom=bin_centers, color=orange, edgecolor='white',
               label='Power Distribution (Wattage)')

mean_pline = ax.axvline(mean_p, color='blue', linestyle='dashed',
                        linewidth=1, alpha=0, label='Mean Power Produced')
tenth_pline = ax.axvline(tenth_p, color='blue', linestyle='dashed',
                         linewidth=1, alpha=0, label='10th Percentile')
ninety_pline = ax.axvline(ninety_p, color='blue', linestyle='dashed',
                          linewidth=1, alpha=0, label='90th Percentile')

ax.set_xlabel('Solar Output Variation (Watts)',fontsize=14)
ax.set_ylabel('Frequency',fontsize=14)
ax.set_title('Power Output Variation Analysis',fontsize=16,
             fontweight='bold', pad=15)
ax.set_xlim(left=bin_centers(0), right=bin_edges(-1))
y_max = max(counts) * 1.1
ax.set_ylim(bottom=0, top=y_max)
ax.legend(loc='upper left', fontsize=16)

def update_bars(progress):
    """Update all bar heights based on their progress."""
for bar, count in zip(bars, counts):
    bar.set_height(count * progress)




# Solar Energy Variability Modeling : Day 1 of The Applications of Monte Carlo Simulations

## Solar Panel's energy output is heavily randomized due to the volatile variables that contribute to it. This simulation seeks to model a wattage output constituent of uncertainty behind random variables such as irradiance fluctiation , temperature variation and more.

# Background Information

### Solar Panel's typically experience diminsihing returns due to increased electron-hole recombination after around 25 degrees celsius (77 farenheight). The temperature coefficent of 0.004 quantifies this diminishing effect by reducing base effiency by 0.004 per degree over 25 celsius the panel hits.
### Wattage Converted is modeled as :
### n(t) = n(o) x (1 - tc x (t - tm))
### n(t) = wattage converted
### n(o) = average watts converted
### tc = temperature coefficent
### t = daily temperature
### tm = temperature max benefits

### Irradiance and Temperature are modeled as normal distrubutions.

## Uses :
### - NumPy 
### - Matplotlib

## Data Results
### Mean Wattage Produced : 252.34W
### Standard Deviation of Power : 36.12W
### 90% Confidence Interval : 185.22 - 318.35

## David Nash
### - LinkedIn : David Nash www.linkedin.com/in/david-solomon-nash
### - Github : davidsnashhgit
### - Email : davidnash240@gmail.com
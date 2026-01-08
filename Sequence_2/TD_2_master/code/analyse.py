# use the datasheet - T° 25°C
from numpy import arange
from matplotlib.pyplot import figure, plot, xlabel, ylabel, title, grid, legend, show

V= arange(0.0,10.0,0.5)
f= [1660,1739,1813,1956,2032,2112,2189,2263,2335,2404,2469,2532,2591,2647,2700,2751,2797,2842,2884,2925]
p = [7.96,8.25,8.34,8.49,8.56,8.75,8.97,9.13,9.05,9.0,8.92,8.83,8.65,8.52,8.39,8.21,8.19,8.01,8.04,8.86]

figure(figsize=(12,8))
plot(V,f,'+-r')
xlabel('V tune (V)')
ylabel('Frequency (MHz)')
grid()
title("Frequency @25°C")

figure(figsize=(12,8))
plot(V,p,'+-b')
xlabel('V tune (V)')
ylabel('Power (dBm)')
grid()
title("Power @25°C")

show()
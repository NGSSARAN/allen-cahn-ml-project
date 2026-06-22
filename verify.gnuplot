set polar
set angles radians
set grid polar
set trange [-pi:pi]
set samples 1000
set size square
set key outside

# Coefficients obtained from Python
a0  =  5.000000000003
a1  =  0.000000000003
a2  = -0.000000000005
a3  = -1.500000000005
a4  =  0.000000000003
a5  =  0.800000000001
a6  = -0.000000000005
a7  =  0.000000000008
a8  = -0.000000000007
a9  = -0.000000000004
a10 =  0.000000000000

r_pred(t) = a0 + a1*cos(1*t) + a2*cos(2*t) + a3*cos(3*t) \
           + a4*cos(4*t) + a5*cos(5*t) + a6*cos(6*t) \
           + a7*cos(7*t) + a8*cos(8*t) + a9*cos(9*t) \
           + a10*cos(10*t)

# Plot predicted curve only
# plot r_pred(t) with lines lw 2 title "Predicted cosine fit"

# Plot original data + predicted curve together
# (requires r_theta_output.csv with columns: theta_radians, theta_degrees, r)
plot "r_theta_output.csv" using 1:3 with points pt 7 ps 0.8 title "Original data", \
     r_pred(t) with lines lw 2 title "Predicted"

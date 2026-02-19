import numpy as np
import matplotlib.pyplot as plt #intend to add plot later

A0 = 2 #as defined in the assignment

#asking the user for inputs

"""

frequency > 0
0.1<a1<50
minimum fractional intensity <1 and >0

"""

f = float(input("What is the frequency of oscillations?\n"))
a1 = float(input("What is the value of a1?\n"))
Imin = float(input("what is the minimum fractional intensity?\n"))



#convert frequency to a2 and time period T

a2 = 2*np.pi*f
T = 1/f #Time period of the oscillations

#Amplitude formula
#x is A0, y is a1, z is a2, t is time elapsed, At is amplitude at time t

"""
Needs to vary t and keep x y z constant
"""

def amplitude(x,y,z,t):
    At = (np.cos(z*t))/(x + y*t**2)
    return At

#Amplitude over time
#The step needs to be the time period of oscillations

"""
Calculates the amplitude at each peak, ie the max amplitude
"""
MaxA = []

for time in np.arange (0, 10, T):
    
    MaxA.append(amplitude(A0, a1, a2, time))

        
MaxA = np.array(MaxA)

#Converting amplitues to fractional intensity

I_f = 4*(MaxA)**2

#inspecting each element in I_f

n_osc = -1 #number of oscillations, begins at -1 so the intial position is not counted

for i in I_f:
    if i < Imin:
        t_osc = T*(n_osc - 1)
        print(i)
        print("The number of oscillations are", n_osc)
        print("It took {0:.3f} seconds to complete all these oscillations".format(t_osc))
        break
    else:
        n_osc += 1
        print(i)

"""
IDEAS

-reject out of bound values
-ask user if plot wants to be saved
-run again clause
-animation of oscillation 
-find the exact moment it goes under If min the final time

-Plot showing entire oscillation, like in the example (Amplitude, intensity, against time, the amplitude without cosine[aka envolope])
-quality factor
-let user plot multiple graphs by varying f and a1, explain the effect of varying (a1 is damping?)
-explain inner workings of code
-plot envolope and annotate half, 10%, 1% intentisty eg
-compare to other models eg exp(-kt)
-find the effective end of oscillations, eg If < 0.005
-use more mathematical peak detection, if I[i-1] < I[i] and I[i+1] > I[i]:
-energy = integral intensity.dt
-plot with a log scale


"""



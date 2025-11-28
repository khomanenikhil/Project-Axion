import healpy as hp
import matplotlib.pyplot as plt
import numpy as np

# Load the HEALPix map
map = hp.read_map("planck_tmap2015_1024_comm.fits")

# Compute the angular power spectrum
cl = hp.anafast(map)

# Define ell array
ell = np.arange(len(cl))

# Plot the result
plt.plot(ell, cl)
plt.xlabel(r"Multipole $\ell$")
plt.ylabel(r"$C_\ell$")
plt.title("Power Spectrum")
plt.yscale("log")
plt.grid(True)
plt.show()
from pylab import *
import healpy as hp
 
map = hp.read_map(str(sys.argv[1]))
 
print("max(map) = ", np.max(map))
print("min(map) = ", np.min(map))
 
nmin = input("new minimum: ")
nmax = input("new maximum: ")
 
hp.mollview(map,cmap='jet',min=nmin,max=nmax,xsize=2048,cbar=True)
plt.show()
import pynbody
import matplotlib.pylab as plt
import pynbody.plot as pp
import pynbody.plot.sph as sph

if __name__ == "__main__":
    for i in range(48, 1025, 8):
        s = pynbody.load("/home/jnzeron/joseph_AGN_run_2/g1536.%06d" % i)
        h = s.halos()
        s.physical_units()
        pynbody.analysis.angmom.faceon(h[1])
        sph.image(h[1].g, qty="rho", units="Msol pc**-2", width=100, cmap="CMRmap", show_cbar = False);
        BHs = h[1].s['tform'] < 0
        plt.plot(h[1].s[BHs]['x'], h[1].s[BHs]['y'], color = 'k', linestyle = 'none', marker = 'o')
        plt.ylim(-50, 50)
        plt.xlim(-50, 50)
        speed = plt.quiver(h[1].s[BHs]['x'], h[1].s[BHs]['y'], h[1].s[BHs]['vx'], h[1].s[BHs]['vy'], color = 'w')
        plt.quiverkey(speed, 40, 40, 200, '200km/s', coordinates = 'data', labelcolor = 'w') 
        plt.text(-45, 45, 'z = %3.2f'%s.properties['z'], color = 'w')
        plt.axis('off')
        plt.savefig('TEST%06d.png' %i, bbox_inches = 'tight')

import pynbody as pyn

if __name__ == "__main__":
    for i in range(8,353,8):
        sim = pyn.load("g1536.%06d" % i)
        h = sim.halos()

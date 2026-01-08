import numpy as np
from scipy.signal import unit_impulse
from sk_dsp_comm.sigsys import rect, conv_integral

def MovingAverage(input_data, data_size, window_size, filtered_data):
    """
    Moving average
    """
    _window_size = window_size

    for i in range(data_size):
        if (i < window_size - 1):
            _window_size = i + 1
        else:
            _window_size = window_size

        for j in range(_window_size):
            filtered_data[i] += input_data[i - j]

        filtered_data[i] /= _window_size

def Spectrum_analyser(sig_in, fc=1500, span=3000, rbw=10, vbw=10, Att=30, ref_lev=10):
    """
    Spectrum-analyser
    vbw : 1000, 100, 10, 1, 0.1
    """
    pb = False
    NB_point = 501
    delta_f = span / NB_point
    if rbw < delta_f:
        pb = True
    fmin = fc - span / 2
    fmax = fc + span / 2
    df = rbw / 50.0

    if vbw == 1000:
        vbw_c = 1
    elif vbw == 100:
        vbw_c = 2
    elif vbw == 10:
        vbw_c = 5
    elif vbw == 1:
        vbw_c = 10
    elif vbw == 0.1:
        vbw_c = 20
    else:
        vbw_c = 1

    f = np.arange(fmin, fmax, df)
    inrf = np.zeros_like(f)
    for i in range(len(sig_in)):
        fcw = sig_in[i][0]
        Pcw = sig_in[i][1]
        ind = np.argwhere(f >= fcw)
        if ind.size > 0:
            if min(ind) != 0:
                Pin = 10**(Pcw / 10)
                inrf += np.sqrt(Pin) * unit_impulse(f.shape, idx=min(ind))
            else:
                inrf += np.zeros_like(f)
        else:
            inrf += np.zeros_like(f)

    # RBW filter
    frbw = np.arange(-3 * rbw, 3 * rbw, df)
    # srbw = rect(frbw,rbw)
    srbw = np.exp(-frbw**2 / rbw**2)  # gaussian filter

    sif, fif = conv_integral(inrf, f, srbw, frbw)
    sif = sif / df

    # noise
    N = len(fif)
    dbm_hz = -155
    bw = rbw * 1e6
    dbm = dbm_hz + 10 * np.log10(bw) + Att
    vrms = np.sqrt(10**(dbm / 10))
    noise = np.random.randn(N)
    noise = np.sqrt(2) * vrms * noise / np.std(noise)

    # decimate
    if len(fif) > NB_point:
        fac = int(round(len(fif) / NB_point))
        fv = fif[::fac]
        sv = sif[::fac]
        nv = noise[::fac]
    else:
        fv = fif
        sv = sif
        nv = noise

    # logscale
    nvl = 20 * np.log10(abs(nv))
    svl = 20 * np.log10(abs(sv + 1e-50))

    # vbw
    data_size = len(fv)
    window_size = vbw_c
    nout = np.zeros_like(fv)

    MovingAverage(nvl, data_size, window_size, nout)

    # add noise
    sif_t = svl
    ind = np.argwhere(svl <= nout)
    if len(ind) > 0:
        sif_t[ind] = nout[ind]

    swt = 300 * span * 1e6 / (rbw * 1e6 * vbw * 1e3)

    return fv, sif_t, swt, pb

def set_marker(fv, sif, fm2):
    """
    set marker
    """
    # marker peak
    ind = np.argwhere(sif == max(sif))
    if ind.size > 0:
        Pm1 = sif[ind][0][0]
        fm1 = fv[ind][0][0]
    else: # cas ou le pic n'est pas dans la fenetre
        Pm1 = sif[0]
        fm1 = fv[0]


    # second marker
    if (fm2 <= fv[-1]) & (fm2 >= fv[0]):
        ind = min(np.argwhere(fv >= fm2))
        Pm2 = sif[ind][0]
        fm2 = fv[ind][0]
    else:
        Pm2 = sif[-1]
        fm2 = fv[-1]
    return [(Pm1, fm1), (Pm2, fm2)]

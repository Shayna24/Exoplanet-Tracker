from lightkurve import search_targetpixelfile
import matplotlib.pyplot as plt
import numpy as np

pixelfile = search_targetpixelfile("KIC 6922244", quarter = 4).download() #quality_bitmask='hardest'
pixelfile.plot(frame=1)
light_curve = pixelfile.to_lightcurve(aperture_mask = pixelfile.pipeline_mask) #'all'

light_curve.time, light_curve.flux
print(light_curve.time, light_curve.flux)
light_curve.plot() #tabby's star 8462852 quarter 16

flat_lc = light_curve.flatten(window_length = 40)
flat_lc.plot()

periodogram = flat_lc.to_periodogram(method = 'bls', period = np.arange(0.3, 10, 0.001), duration=0.1)
periodogram.plot()

best_fit = periodogram.period_at_max_power
best_fit = round(best_fit, 3)
print(f"Best fit period: {best_fit}")

folded_lc = flat_lc.fold(period = 3.5225)
folded_lc.plot()




plt.show()
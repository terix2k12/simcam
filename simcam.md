## TODO
- send audio via UDP or socket instead of flask
- dont send it all the time...
- compress audio?

- mit repeater verbunden?
- button kaufen zum restarten
- reconnect skript?
- power managemengt? `sudo iwconfig wlan0 power off` nach jedem reboot?
- dhcp missing?

# Questions?

which wavelength?
how many watts?
which angle?
how to connect to pi zero?
do i need a lens?
power
	dauerstrom ampere volt?
	was kann der pi zero?

That said, NumPy is the backbone for many popular audio libraries like librosa, scipy, and even parts of pydub. It helps you understand what’s really happening under the hood when you apply effects or manipulate sound.

## references
https://projects.raspberrypi.org/de-DE/projects/infrared-bird-box/5

https://electreeks.de/raspberry-pi-kameras/21-raspberry-pi-kamera-modul-mit-automatik-infrarot-sperrfilter-full-hd-mit-infrarot-leds

https://thepihut.com/products/850nm-ir-led-modules

https://forums.raspberrypi.com/viewtopic.php?t=274243

https://projects.raspberrypi.org/de-DE/projects/infrared-bird-box/5


pin out
https://pinout.xyz/pinout/io_pi_zero

https://blog.helmutkarger.de/raspberry-video-camera-teil-6-stromversorgung/




cooler typ: https://stamm-wilbrandt.de/en/

## pyaudio
The `frames_per_buffer` parameter in PyAudio specifies the number of audio frames that are processed per buffer. Properly setting this value is a balance between latency and system performance: lower values reduce audio latency but increase CPU usage, while higher values decrease CPU overhead but can introduce delay and even choppy output if set too high.

`channels` 1 is mono, 2 is stereo

## concepts 

To analyze audio from PyAudio for a baby monitor—such as detecting certain frequencies or noise thresholds—here are some practical approaches and techniques:
Key Concepts

    Frequency Analysis: Use Fourier Transform methods like Fast Fourier Transform (FFT) to convert audio from time domain to frequency domain. This reveals the intensity of different frequency components.

    Noise Thresholds: Monitor audio amplitude levels to detect if sound exceeds predefined noise thresholds indicating crying or loud sounds.

    Filtering Frequencies: Use bandpass filters to focus only on frequency ranges relevant to baby sounds (e.g., human voice frequencies roughly 300Hz to 2500Hz).

Implementation Steps

    Capture Audio with PyAudio
    Capture audio frames with stream.read() in chunks.

    Convert Audio Data to Numpy Array
    Convert raw byte audio data to a numpy array for numerical processing.

    Perform FFT for Frequency Analysis
    Apply FFT on the numpy array chunk to get frequency spectrum.

        Identify peaks in frequency bands important for baby cries.

    Calculate RMS or Peak Amplitude
    Compute overall or band-specific amplitude to detect if sound exceeds a noise threshold.

    Set Thresholds for Alerts
    For example, if amplitude or certain frequency bands exceed threshold, trigger an alert or start recording.

## audio

https://en.wikipedia.org/wiki/Voice_activity_detection

## ir illuminator 

https://www.amazon.de/Lonnky-IR-Beleuchtung-Kameras-Quest2-Quest3/dp/B0CSYP2LSC/ref=sr_1_2_sspa?crid=24C0HV9B4Z8L7&dib=eyJ2IjoiMSJ9.QHXThZYOIH2jH2ctTtTV8jqEqtVsWg_u1C5bxUQ4NdDnZXr_hndJgEma29ADXEsmmLOhrzzbI5ZLX-6smjpb2SmwvMVxcHyXsXSMONhOezsyCH15xOBb41dELltnomKyNi_ci0hLUa_QAmG7O1V4HZGY0KiqK9CrP1-l0p0FeFRnDhNy11M6OxLY-U674FuXdMfdPlWLgM8x3oQsJglFvQy9u53sOMotfaiVLE5kTeTZrEdytNiSO0NG86uNbqKv3kEqMSu5xY2bE_fwXaz_jVC9uOjz4GKg5hY1yPfGiPo.KDUw90NWNguAHP-sbLarJqIXAigDGSIXPIN54tcc8W4&dib_tag=se&keywords=ir%2Billuminator&qid=1758899739&sprefix=ir%2Billu%2Caps%2C94&sr=8-2-spons&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&th=1
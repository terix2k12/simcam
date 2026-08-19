import audioop
import math

import pyaudio
# import numpy as np

CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1 # Mono
# RATE = 44100
RATE = 48000

some_volume_threshold = 8000

class SimonMic:

    audio: pyaudio.PyAudio
    # TODO isStarted isStreaming (threading, exceptions etc?)

    stream: pyaudio.Stream

    rms: int = 0
    decibels: float = 0
    detection: bool = False

    def start(self):
        self.audio = pyaudio.PyAudio()

    def stop(self):
        self.audio.terminate()

    def start_stream(self):
        print("start stream")
        self.stream = self.audio.open(
            format=FORMAT,
            channels=CHANNELS,
            rate=RATE,
            input=True,
            frames_per_buffer=CHUNK)

    def stop_stream(self):
        print("stop stream")
        self.stream.stop_stream()
        self.stream.close()

    # WAV header for browser playback, sent once
    def wav_header(self):
        datasize = 2000*10**6
        return (
            b'RIFF'
            + (datasize + 36).to_bytes(4, 'little')
            + b'WAVEfmt '
            + (16).to_bytes(4, 'little')   # size of fmt chunk
            + (1).to_bytes(2, 'little')    # format (PCM)
            + CHANNELS.to_bytes(2, 'little')
            + RATE.to_bytes(4, 'little')
            + (RATE * CHANNELS * 2).to_bytes(4, 'little')
            + (CHANNELS * 2).to_bytes(2, 'little')
            + (16).to_bytes(2, 'little')   # bits per sample
            + b'data'
            + (datasize).to_bytes(4, 'little')
        )

    def generate_audio_stream(self) -> bytes:
        try:
            first = True
            while True:
                data = self.stream.read(CHUNK, exception_on_overflow=False)
                self.analyze_audio(data)
                if first:
                    yield self.wav_header() + data
                    first = False
                else:
                    yield data
        except Exception as e:
            print(e)

    def analyze_audio(self, data):
        self.rms = audioop.rms(data, 2)
        self.decibels = 20 * math.log10(self.rms)
        print(f"Root mean square: {self.rms} / Decibels: {self.decibels}")
        if self.rms > some_volume_threshold:
            print(f"Noise detected {self.rms}")
            self.detection = True
            # return rms, decibels, True
        #return rms, decibels, False
        self.detection = False

# def analyze_audio_fft(data):
#     audio_data = np.frombuffer(data, dtype=np.int16)
#     fft_data = np.fft.rfft(audio_data)
#     freqs = np.fft.rfftfreq(len(audio_data), 1/RATE)
#     # Focus on frequencies between 300 and 2500 Hz
#     relevant_freqs = (freqs > 300) & (freqs < 2500)
#     band_power = np.abs(fft_data[relevant_freqs]).mean()
#     amplitude = rms(audio_data)
#     # rms root mean square use audiooop python 3.12, for cheking volum, convert to decibels
#     print("Band power:", band_power)
#     print("Amplitude:", amplitude)
#     if band_power > some_band_threshold or amplitude > some_amplitude_threshold:
#         print("Noise detected - possible baby crying")

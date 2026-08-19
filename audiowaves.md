There are several ways to display audio waves (audiowaves) using JavaScript, primarily through the Web Audio API and Canvas API for rendering visuals. Here are some popular approaches and libraries for creating audio waveform visualizations:

1. Wave.js Library:
- Provides several animation options for audio visualizations.
- Usage involves linking an audio element and canvas element, then adding animations like wave or square shapes.
- Easy integration with CDN or npm install.
- Example usage:
```js
let audioElement = document.querySelector("#audioElmId");
let canvasElement = document.querySelector("#canvasElmId");
let wave = new Wave(audioElement, canvasElement);
wave.addAnimation(new wave.animations.Wave({ lineWidth: 10, lineColor: "red", count: 20 }));
```
This library animates the canvas based on the audio source when played.[1]

2. Manual Visualizer with Web Audio API and Canvas:
- Create an AudioContext and an AnalyserNode to extract audio waveform data.
- Use Canvas to draw the waveform based on frequency/time-domain data from the audio.
- Fetch or load an audio file, decode it with AudioContext, and continuously update the canvas with waveform data while playing.
- This approach lets you customize the visualization fully.
- A useful tutorial example demonstrates creating a bar or waveform visualizer from scratch with vanilla JavaScript ,.[3][5]

3. Wavesurfer.js Library:
- Specialized audio waveform player and visualizer.
- Responsive and customizable.
- Supports HTML5 Audio and Web Audio.
- Easy to instantiate with a container and audio URL.
- Example usage:
```js
const wavesurfer = WaveSurfer.create({
  container: '#waveform',
  waveColor: '#4F4A85',
  progressColor: '#383351',
  url: '/audio.mp3'
});
wavesurfer.on('interaction', () => {
  wavesurfer.play();
});
```
A popular open-source choice for waveform display.[6]

Summary: For a full-featured, customizable waveform display, Wavesurfer.js is a great choice. For learning or custom visualizations, manually using the Web Audio API and Canvas is recommended. For simpler integration with predefined animations, Wave.js is useful.

If desired, I can provide sample code to build a basic audio waveform visualizer with JavaScript and Canvas. Would that be helpful?

[1](https://github.com/foobar404/Wave.js/)
[2](https://stackoverflow.com/questions/6170169/waveform-visualization-in-javascript-from-audio)
[3](https://blog.logrocket.com/audio-visualizer-from-scratch-javascript/)
[4](https://www.youtube.com/watch?v=FK0867WUbvE)
[5](https://css-tricks.com/making-an-audio-waveform-visualizer-with-vanilla-javascript/)
[6](https://wavesurfer.xyz)
[7](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Visualizations_with_Web_Audio_API)
[8](https://www.smashingmagazine.com/2022/03/audio-visualization-javascript-gsap-part1/)
[9](https://www.youtube.com/watch?v=f0dwg99EVfo)
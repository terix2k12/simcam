Here is an exact example to install and run Motion on Debian Linux for streaming video with motion detection:

1. Install Motion from Debian's repositories:
```bash
sudo apt-get update
sudo apt-get install motion
```

2. Copy the default configuration file to your home directory for editing:
```bash
mkdir -p ~/.motion
cp /etc/motion/motion.conf ~/.motion/motion.conf
```

3. Edit the copied config file:
```bash
nano ~/.motion/motion.conf
```
Make some key changes:
- Set `daemon on` to run as a background service.
- Set `stream_localhost off` to allow client access from other machines.
- Configure `stream_port 8081` (or your chosen port).
- Set `threshold` and other motion detection parameters as desired.
- Specify your video device if needed, e.g., `videodevice /dev/video0`.

4. Start the Motion daemon:
```bash
sudo motion -c ~/.motion/motion.conf
```

5. Now clients can watch the motion-detected video stream by navigating to:
```
http://<your-debian-ip>:8081/
```

This will show live video with motion detection enabled through the configured port.

Additional tips:
- Motion logs and video files are saved according to your config (default is in your home `.motion` folder).
- Use `systemctl` to run Motion as a service if desired.
- Adjust motion detection sensitivity in the config file parameters like `threshold`, `noise_level`, `minimum_motion_frames`.

This setup works well for Debian and Debian-based Linux systems to stream motion-detected video to clients over the network.[1][5][7]

[1](https://www.lavrsen.dk/foswiki/bin/view/Motion/MotionGuideInstallation)
[2](https://github.com/motioneye-project/motioneye/wiki/Install-On-Debian)
[3](https://github.com/motioneye-project/motioneye/wiki/Installation)
[4](https://wiki.instar.com/en/Software/Linux/MotionEye/)
[5](https://www.reddit.com/r/linux/comments/2noewh/getting_started_with_motion/)
[6](https://wiki.instar.com/de/Software/Linux/MotionEye/)
[7](https://motion-project.github.io/3.4.1/motion_guide.html)
[8](https://linuxwiki.de/motion)
[9](https://www.linux.com/training-tutorials/how-operate-linux-spycams-motion/)
[10](https://www.youtube.com/watch?v=NwDLkMPLTw0)
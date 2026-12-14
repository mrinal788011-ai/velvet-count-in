# Velvet Count-In

The stage goes dark just before the downbeat. Cue the band through five tempo changes using your internal clock.

Run `python3 game.py` in an interactive terminal using Python 3.6 or newer. Press Enter to start a cue, count the displayed beat intervals, then press Enter again. For example, two intervals at 60 BPM take two seconds. Land within 250 milliseconds to score. Three hits earn an encore. Enter `q` at a start prompt to leave. All timing uses the standard library monotonic clock. No audio hardware or packages are required.

LAMBORGHINI RACING + GAMING GIRL (MOBILE PORTRAIT)

This version gives the racing game most of the phone screen and keeps the
Gaming Girl panel short above it. The girl uses shuffled dialogue lines and
waits between comments so she does not repeat the same short loop.

Run locally on Windows (optional):
  python -m venv venv
  venv\\Scripts\\activate
  pip install -r requirements.txt
  streamlit run app.py

Files:
  app.py
  requirements.txt
  README.txt
  gaming_girl.png

MOBILE YOUTUBE LIVE:
1. The app must first be deployed to a public web URL. A local Python app
   running only on a PC cannot be opened from the phone over the internet.
2. Open that public URL in Chrome on the Android phone and keep the page open.
3. In the YouTube app choose Create (+) > Live > Screencast, then Go Live.
   Alternatively, PRISM Live Studio supports Screen/Screencast broadcasting.
4. Switch back to Chrome so viewers see the game page.

YouTube mobile live generally requires at least 50 subscribers, a verified
channel, no live restrictions in the last 90 days, and live streaming enabled.
The first activation may take up to 24 hours.

VOICE:
The Voice button uses the phone browser's built-in speech synthesis. The
available Hindi voice differs by phone/browser; a natural studio-quality
female voice cannot be guaranteed without a dedicated TTS service/API.

IMPORTANT:
The Gaming Girl is a generated still portrait with a subtle zoom, not live
video, facial animation, or lip-synced speech. Three.js loads from a public
CDN, so the phone needs an internet connection.

AI Lamborghini Racing + Gaming Girl Streamer Layout

Run in VS Code:
  python -m venv venv
  venv\Scripts\activate        (Windows)
  pip install -r requirements.txt
  streamlit run app.py

Project files:
  app.py              Streamlit app + 3D AI traffic racing game
  gaming_girl.png     Generated illustrative streamer portrait

The top avatar panel uses a generated still image with subtle zoom and optional
browser text-to-speech commentary. It is NOT a live human, real-time AI video,
or true lip-synced talking avatar. Speech uses the browser's available voice
and may vary by browser/device. Click Voice ON in the avatar panel to enable it.

The game loads Three.js from a public CDN, so the browser needs internet.
For YouTube LIVE, capture the deployed/local app in OBS and stream through
YouTube Studio. Keep the browser/game and OBS running for the stream.

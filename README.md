# eKYC Customer Onboarding Linux Python Flask, a small integration example

Verify new customers during digital onboarding by matching a live selfie against the ID document photo.

A Linux (Python Flask) starter for ekyc customer onboarding, built around the FaceOnLive SDK.

## Files

```
linux-flask-ekyc-onboarding-demo/
├── README.md
├── .gitignore
├── app.py
├── requirements.txt
├── frontend/index.html
├── frontend/styles.css
└── frontend/app.js
```

## Prerequisites

- Python 3
- Linux with a browser for the capture page
- The FaceOnLive Linux SDK package

## Why this starter

- Remote account opening with a live selfie check
- Matching the selfie against the ID card or passport photo
- Blocking printed photos, screen replays and masks
- Built on the [FaceOnLive SDK](https://github.com/FaceOnLive/Face-Recognition-SDK-Linux), written in Python
- Includes a browser capture page in `frontend/` and a backend in Python

## Handling data safely

- Never commit license keys, secrets or customer images.
- Test liveness and matching with consented test data only.

## Setup

1. Download the SDK files from [Face-Recognition-SDK-Linux releases](https://github.com/FaceOnLive/Face-Recognition-SDK-Linux/releases).
2. Request a license key from [FaceOnLive](https://solutions.faceonlive.si) and keep it out of source control.
3. Add the SDK following the integration guide in [Face-Recognition-SDK-Linux](https://github.com/FaceOnLive/Face-Recognition-SDK-Linux).
4. Start the on-premise SDK service on port 8092, activate it with your license, then start this backend and open `frontend/index.html` in a browser.

Tip: In production, put the Flask app behind a reverse proxy and terminate TLS there.

## Use case notes

Digital onboarding has to prove that the person on camera is the person on the document. The live selfie is the capture and the document photo is the reference, so the match step can be added once your backend is in place.

## Related SDKs

- [Face Recognition SDK](https://solutions.faceonlive.si)
- [Face Liveness Detection SDK](https://solutions.faceonlive.si)
- [ID Card and Passport Recognition SDK](https://solutions.faceonlive.si)

## Feedback

Found something off? Open an issue here. Engine questions belong in [Face-Recognition-SDK-Linux](https://github.com/FaceOnLive/Face-Recognition-SDK-Linux).

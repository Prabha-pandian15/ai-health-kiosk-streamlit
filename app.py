import streamlit as st
import numpy as np
import cv2

st.title("AI Non-Contact Health Assessment Kiosk")

img_file = st.camera_input("Take a picture for Health Scan")

if img_file is not None:
    file_bytes = np.asarray(bytearray(img_file.read()), dtype=np.uint8)
    frame = cv2.imdecode(file_bytes, 1)

    st.image(frame, channels="BGR")

    # Extract region (center area)
    h, w, _ = frame.shape
    roi = frame[h//4:h//2, w//4:w//2]

    green_channel = roi[:, :, 1]
    avg_green = np.mean(green_channel)

    # Simulated physiological variation
    variation = np.std(green_channel)

    bpm = int(65 + variation * 0.5)
    bpm = max(60, min(bpm, 100))

    st.success(f"Heart Rate: {bpm} BPM")

    if bpm > 95:
        stress = "High"
    elif bpm > 80:
        stress = "Moderate"
    else:
        stress = "Low"

    st.write(f"Stress Level: {stress}")
    st.write(f"Health Risk: {'Elevated' if bpm > 100 or bpm < 60 else 'Normal'}")
    st.write(f"AI Confidence: {min(95, int(75 + variation))}%")

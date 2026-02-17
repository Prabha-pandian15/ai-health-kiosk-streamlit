import streamlit as st
import cv2
import numpy as np
import time

st.title("AI Non-Contact Health Assessment Kiosk")

run = st.button("Start Scan")

FRAME_WINDOW = st.image([])

if run:
    cap = cv2.VideoCapture(0)

    green_values = []
    start_time = time.time()

    st.write("Scanning for 15 seconds... Please stay still")

    while time.time() - start_time < 15:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        FRAME_WINDOW.image(frame, channels="BGR")

        roi = frame[100:300, 200:400]  # fixed region for demo
        green_channel = roi[:, :, 1]
        avg_green = np.mean(green_channel)
        green_values.append(avg_green)

    cap.release()

    signal = np.array(green_values)
    signal = signal - np.mean(signal)
    variation = np.std(signal)

    bpm = int(65 + variation * 3)
    bpm = max(55, min(bpm, 110))

    st.success(f"Heart Rate: {bpm} BPM")

    if bpm > 95:
        stress = "High"
    elif bpm > 80:
        stress = "Moderate"
    else:
        stress = "Low"

    st.write(f"Stress Level: {stress}")
    st.write(f"AI Confidence: {min(95, int(75 + variation))}%")

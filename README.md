# Gesture-Controlled UI System

A vision-based touchless interaction system built with Python, OpenCV, and MediaPipe.  
This project allowy movs users to trigger desktop actions bing their hand inside predefined on-screen zones captured through a webcam.  

Instead of using a mouse or keyboard, users can interact with the system through hand motion and gesture-based activation.

---

## Overview

This project explores human-computer interaction (HCI) using computer vision.  
It combines:  

- **MediaPipe Hands** for real-time hand detection and tracking  
- **OpenCV Background Subtraction (MOG2)** for motion analysis  
- A **zone-based triggering mechanism** for launching commands  

When a user waves their hand inside a specific zone, the system detects the motion and triggers a corresponding action, such as opening:  

- Google  
- ChatGPT  
- Windows Settings  

To improve reliability, the system includes **motion score accumulation, decay, and cooldown control** to reduce false activations and prevent repeated triggering.  

---

## Features

- Real-time hand tracking using webcam input  
- Touchless gesture-based interaction  
- Predefined hot zones for different commands  
- Motion detection using background subtraction  
- Trigger stabilization using:  
  - Score accumulation  
  - Decay mechanism  
  - Cooldown timer  
- Launch desktop/browser actions automatically  

---

## How It Works

### 1. Hand Detection
The system uses MediaPipe Hands to detect the user's hand and extract 21 hand landmarks in real time.  

### 2. Hand Bounding Box
A bounding box is generated around the detected hand based on the landmark positions.  

### 3. Motion Detection
Using OpenCV's MOG2 background subtractor, the system detects motion in the webcam frame.  

### 4. Zone Overlap Analysis
Instead of analyzing the whole screen, the system only measures motion in the overlapping region between the hand bounding box and each hot zone.  
This helps reduce unnecessary noise and improves detection accuracy.  

### 5. Trigger Logic
- Each zone has a motion score that increases when hand motion is detected and gradually decreases over time.  
- When the score exceeds a threshold, the corresponding action is triggered.  

To avoid repeated activations:  
- The zone score is reset after triggering  
- A cooldown period is applied before the same zone can be activated again  

---

## Technologies

- Python  
- OpenCV  
- MediaPipe  
- NumPy

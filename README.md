RouteNode AI

AI-Powered Rural Intersection Safety System

Predict. Detect. Warn. Protect.

Theme: Safer Speeds on Rural Roads and Highways


Overview

RouteNode AI is an AI- and IoT-powered rural intersection safety prototype.

The system monitors approaching vehicles, evaluates their movement and estimates potential collision risks at rural intersections. Based on the detected conditions, it activates visual and audible warnings to alert road users.

A key design principle is that essential warning functions operate locally without depending on internet connectivity.

«Project Status: Proposed hackathon prototype under development. This is not a certified roadside traffic-control system»

How It Works

1.Detect: Identify vehicles approaching        from the main road and side road.

2.Track: Monitor vehicle direction, distance and speed where supported by the sensors.

3.Predict: Estimate vehicle arrival times and identify potential conflicts.

4.Warn: Activate LED indicators, a display and a buzzer based on the assessed risk.

5.Fail Safe: Detect sensor faults and display a caution state instead of incorrectly indicating that the junction is clear.

6.Record: Store vehicle detections, warning events and system-health information.

Key Features

1.Vehicle Detection: Detects approaching vehicles using sensors.

2.Conflict Prediction: Estimates arrival times to identify potential intersection conflicts.

3.Adaptive Warning System: Provides caution and high-risk warnings based on tested prototype rules.

4.False-Trigger Filtering: Uses direction, distance, speed and confirmation checks to reduce unnecessary alerts.

5.Sensor Health Monitoring: Identifies sensor failures and activates a fault/caution state.

6.Offline Operation: Keeps essential warning functions independent of internet connectivity.

7.Event Dashboard: Displays vehicle detections, warning levels and system status.

Optional Future Features

**Camera-based AI detection of pedestrians, cyclists and animals.

**Visibility monitoring for foggy conditions.

**Solar charging and battery backup.

**Junction risk-ranking dashboard.

**Local phone notifications and future V2X integration.

Hardware Architecture

1)ESP32:
     Main controller

2)Ultrasonic/IR Sensors:
     Vehicle presence and distance             detection.

3)Radar Module:
     Advanced vehicle detection 

4)Led Indicator:
     Visual alerts

5)Buzzer:
     Warning sound

6)Camera:
     AI based road user detection 

7)Battery:
     Back up power supply 


Software Architecture

1)Python:
     Risk calculation and data processing 

2)C/C++:
     For coding in ESP32

3)Flask:
     Backend and dashboard server

4)SQLite:
     Event history and test result storage

5)OpenCV:
     Computer vision integration 

6)HTML,CSS,Javascript:
     Interaction for user from outside 

Development Priorities

Phase 1 – Basic Working Model

- Build a miniature road intersection.
- Connect the ESP32, sensors, display and buzzer.
- Demonstrate vehicle detection and warning activation.

Phase 2 – Intelligent Detection

- Implement direction and distance filtering.
- Add sensor self-checks and fault handling.
- Reduce false warnings.

Phase 3 – Prediction and Dashboard

- Implement arrival-time estimation and conflict detection.
- Develop the Flask dashboard.
- Record events and system status.

Phase 4 – Testing and Validation

- Test normal traffic and potential conflict scenarios.
- Evaluate false alerts and warning response time.
- Demonstrate offline operation and sensor-fault handling.

Project Goals

- Improve awareness of potential vehicle conflicts at rural intersections.
- Demonstrate affordable, modular road-safety technology.
- Provide timely warnings through local hardware.
- Maintain essential warning functionality without internet access.

- **Wokwi Simulation:** [Open Simulation]
https://wokwi.com/projects/484465696865794049

Safety Disclaimer

RouteNode AI is an experimental educational prototype intended for controlled demonstrations. It must not be installed on public roads or connected to real traffic enforcement systems. Its warnings are not a substitute for certified road-safety infrastructure.

Team details:

Team Name:Team CIT

Sanjay — Team Captain

Hariharaprasad — Member

Madhiamuthan — Member

Nidish Kannan — Member

Department: B.Tech Information Technology

Institution: Chennai Institute of Technology

---

RouteNode AI — Predict. Detect. Warn. Protect.
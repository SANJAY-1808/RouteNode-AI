###RouteNode AI 🚦

AI-Powered Rural Intersection Safety System

Predict. Detect. Warn. Protect.

Theme: Safer Speeds on Rural Roads and Highways

---

Overview

RouteNode AI is an AI- and IoT-powered rural intersection safety prototype.

The system monitors approaching vehicles, evaluates their movement and estimates potential collision risks at rural intersections. Based on the detected conditions, it activates visual and audible warnings to alert road users.

A key design principle is that essential warning functions operate locally without depending on internet connectivity.

«Project Status: Proposed hackathon prototype under development. This is not a certified roadside traffic-control system»

How It Works

1. Detect: Identify vehicles approaching from the main road and side road.
2. Track: Monitor vehicle direction, distance and speed where supported by the sensors.
3. Predict: Estimate vehicle arrival times and identify potential conflicts.
4. Warn: Activate LED indicators, a display and a buzzer based on the assessed risk.
5. Fail Safe: Detect sensor faults and display a caution state instead of incorrectly indicating that the junction is clear.
6. Record: Store vehicle detections, warning events and system-health information.

Key Features

- Vehicle Detection: Detects approaching vehicles using sensors.
- Conflict Prediction: Estimates arrival times to identify potential intersection conflicts.
- Adaptive Warning System: Provides caution and high-risk warnings based on tested prototype rules.
- False-Trigger Filtering: Uses direction, distance, speed and confirmation checks to reduce unnecessary alerts.
- Sensor Health Monitoring: Identifies sensor failures and activates a fault/caution state.
- Offline Operation: Keeps essential warning functions independent of internet connectivity.
- Event Dashboard: Displays vehicle detections, warning levels and system status.

Optional Future Features

- Camera-based AI detection of pedestrians, cyclists and animals.
- Visibility monitoring for foggy conditions.
- Solar charging and battery backup.
- Junction risk-ranking dashboard.
- Local phone notifications and future V2X integration.

Hardware Architecture

Component| Purpose
ESP32| Main controller
Ultrasonic / IR Sensors| Vehicle presence and distance detection
Radar Module| Optional advanced vehicle detection
LED Matrix / Display| Warning messages and speed information
LED Indicators| Visual alerts
Buzzer| Audible warnings
Camera| Optional AI-based road-user detection
Battery / Solar Kit| Optional backup-power demonstration

Software Architecture

Technology| Purpose
C/C++| ESP32 firmware and sensor control
Python| Risk calculation and data processing
Flask| Local backend and dashboard server
HTML, CSS, JavaScript| Interactive monitoring dashboard
SQLite| Event history and test-result storage
OpenCV| Optional computer-vision integration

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

Safety Disclaimer

RouteNode AI is an experimental educational prototype intended for controlled demonstrations. It must not be installed on public roads or connected to real traffic enforcement systems. Its warnings are not a substitute for certified road-safety infrastructure.

---

RouteNode AI — Predict. Detect. Warn. Protect.
RouteNode AI – System Architecture

1. Project Overview

RouteNode AI is an AI-powered rural intersection safety system designed to identify approaching vehicles, estimate potential traffic conflicts, and provide early warnings.

Predict. Detect. Warn. Protect

2. System Architecture

The proposed system consists of five major layers:

1. Vehicle Detection Layer: Identifies vehicles using simulated inputs during the initial software development stage. Camera-based detection is planned for future development.

2. Vehicle Tracking Layer: Maintains vehicle information, including road, speed, and distance.

3. Risk Analysis Layer: Estimates vehicle arrival times and evaluates potential intersection conflicts.

4. Warning Layer: Displays risk information and provides warning indicators.

5. Data Storage Layer: Stores vehicle records and risk-analysis events using SQLite.

3. Software Components

Backend:

- Python
- Flask

Vehicle Simulation:

- Python

Risk Analysis:

- Python

Dashboard:

- HTML
- CSS
- JavaScript

Database:

- SQLite

Future Computer Vision:

- OpenCV

4. Hardware Components (Proposed)

- ESP32 microcontroller
- Vehicle detection sensors
- LED indicators
- Display unit
- Buzzer
- Optional camera

Hardware implementation is planned only if the project progresses to the prototype stage.

5. System Operation

1. Vehicle information is received by the system.
2. Vehicle movement information is processed.
3. Estimated arrival times are calculated.
4. Potential conflict risk is evaluated.
5. Risk information is displayed on the dashboard.
6. Warning hardware may be activated in a future physical prototype.

6. Development Status

The current implementation focuses on a software-based simulation. Hardware integration, real-world vehicle detection, and field validation are future development activities.

7. Safety Note

RouteNode AI is a proposed prototype and is not a certified traffic-control or collision-prevention system.

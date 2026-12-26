RouteNode AI – Project Workflow

1. Introduction

RouteNode AI follows a detect, track, predict, warn, and record workflow to improve safety at rural road intersections.

2. Working Process

Step 1: Vehicle Detection

The system receives vehicle information from simulated inputs during the current development stage.

Step 2: Vehicle Tracking

The system maintains details such as:

- Vehicle ID
- Road direction
- Speed
- Distance from intersection

Step 3: Arrival Time Estimation

The system estimates the time required for each vehicle to reach the intersection using its speed and distance.

Step 4: Risk Analysis

The estimated arrival times are compared to identify potential traffic conflicts.

Step 5: Warning Generation

The system assigns a risk level:

- LOW
- MEDIUM
- HIGH

Step 6: Dashboard Display

Vehicle information and estimated risk levels are displayed on the RouteNode AI dashboard.

Step 7: Data Recording

Vehicle information and risk-analysis results can be stored for future analysis.

3. Current Implementation

The current software prototype includes:

- Flask backend
- Simulated vehicle information
- Basic arrival-time calculation
- Initial risk classification
- Web-based dashboard

4. Future Enhancements

- Real-time camera-based vehicle detection
- Vehicle tracking using computer vision
- Improved intersection conflict prediction
- Physical warning indicators
- Sensor integration
- Offline operation

5. Expected Outcome

RouteNode AI aims to provide early warnings about potential vehicle conflicts at rural intersections through vehicle detection, arrival-time estimation, and risk analysis.



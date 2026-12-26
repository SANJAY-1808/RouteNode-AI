RouteNode AI

AI/IoT-Based Rural Intersection Safety System

Predict. Detect. Warn. Protect.

• Hackathon: IIT Road Safety Hackathon
• Theme: Safer Speeds on Rural Roads and Highways
• Team Name: Team CIT

1. Theme and Problem

Rural roads and highway intersections can present serious safety challenges. Limited visibility, approaching vehicles from different directions, and difficulty judging vehicle arrival times can increase the risk of traffic conflicts.

Drivers entering an intersection may not always have sufficient information about approaching traffic.

RouteNode AI addresses this challenge through an intelligent intersection-warning prototype that monitors approaching objects, estimates their arrival times using available values, and provides visual and audible warnings when a potential traffic conflict is identified.

The main objective is to improve traffic awareness and encourage safer decisions at rural intersections.

2. Solution Overview

RouteNode AI is an IoT-based rural intersection safety prototype designed to monitor two approaching roads: the Main Road and the Side Road.

The prototype uses an ESP32 controller and two ultrasonic sensors to measure the distance of approaching objects. Its programmed logic evaluates the readings and activates warning indicators when a potential conflict is detected.

Essential warning functions are designed to operate locally without an internet connection.

Key Features

• Two-Road Monitoring: Monitors approaching objects from the Main Road and Side Road.
• Distance Measurement: Uses two HC-SR04 ultrasonic sensors.
• Arrival-Time Estimation: Calculates approximate arrival times from distance and speed values.
• Risk Assessment: Evaluates approaching traffic using programmed prototype rules.
• Visual Warnings: Uses green, yellow and red LED indicators.
• Audio Warnings: Activates a buzzer during a warning condition.
• Sensor Fault Handling: Intended to show a caution state when readings are invalid.
• Offline Operation: Essential ESP32 warning logic is designed to run locally.

Intended users: Road-safety researchers, rural intersection planners and developers exploring affordable intersection-warning technology.

3. How It Works

1. Detection: Ultrasonic sensors measure approaching objects on both roads.
2. Measurement: The ESP32 receives distance readings from both sensors.
3. Estimation: Programmed logic calculates approximate arrival times.
4. Risk Analysis: Arrival times are compared to identify potential conflicts.
5. Warning: LEDs and the buzzer give visual and audible warnings.
6. Fault Handling: Invalid readings should trigger a caution state, never a “clear” state.

System Architecture

Input

• Main Road HC-SR04: Measures object distance on the Main Road.
• Side Road HC-SR04: Measures object distance on the Side Road.

Processing

• ESP32: Main controller.
• Risk Analysis: Evaluates readings and estimates potential conflicts.
• Warning Logic: Determines the warning level.

Output

• Green LED: Normal status.
• Yellow LED: Caution status.
• Red LED: High-risk warning.
• Buzzer: Audible warning.

Software Architecture

• C/C++: ESP32 firmware development.
• Python: Backend and risk-analysis processing.
• Flask: API and dashboard server.
• SQLite: Planned event history and log storage.
• HTML: Dashboard structure.
• CSS: Dashboard styling.
• JavaScript: Dashboard interaction.

Implementation note: The Wokwi ESP32 simulation has been run, and normal-traffic and potential-conflict warnings have been observed. Backend integration and database logging are separate development tasks.

4. Setup and Run

Requirements

• Python 3
• Flask
• SQLite
• Modern web browser
• Wokwi account

Hardware Simulation

1. Open the Wokwi simulation using the link in Section 7.
2. Start the ESP32 simulation.
3. Observe the ultrasonic sensor readings.
4. Adjust the sensor distances to simulate approaching objects.
5. Observe the LED and buzzer responses.

Backend Setup

Backend setup instructions will be finalised after Flask API, database and dashboard integration is completed.

TODO: Add verified installation commands and final run instructions.

5. Data or Components

Hardware Components

• ESP32 DevKit: Main controller.
• 2 × HC-SR04 Ultrasonic Sensors: Distance measurement.
• Green LED: Normal indication.
• Yellow LED: Caution indication.
• Red LED: High-risk warning.
• Buzzer: Audio warning.
• Resistors: LED circuit protection.
• Jumper Wires: Electrical connections.
• Breadboard: Circuit assembly.

Estimated Hardware Cost: To be updated after confirming component prices.

Software Tools

• Wokwi: Hardware simulation.
• Programming languages and frameworks are listed under Software Architecture.

Data

The current demonstration uses simulated sensor readings and programmed speed values. These do not represent verified real-world traffic measurements.

6. Results

• Normal Traffic: LOW risk indication, green LED on, buzzer off.
• Potential Conflict: Warning and buzzer activated when both sensors were set to about 100 cm.
• LED Indicators: Reported working during simulation.
• Buzzer: Reported audible during the potential-conflict simulation.

Testing note: These are virtual simulation observations, not road tests. Response times and accuracy have not been measured.

Current Limitations

• Ultrasonic sensors measure distance; they do not identify vehicles.
• Simulated speed values are not validated real-world measurements.
• Arrival-time calculations are approximate.
• Risk analysis is a prototype heuristic, not a validated collision-prediction model.
• Wokwi simulation does not prove real-world reliability.
• Backend integration and SQLite event logging are still pending.

7. Demo and Pitch Links

• GitHub Repository: https://github.com/SANJAY-1808/RouteNode-AI
• Wokwi Simulation: https://wokwi.com/projects/484465696865794049
• Pitch Deck:In documentation folder.

8. Team

• Team Name: Team CIT
• Institution: Chennai Institute of Technology
• Department: B.Tech Information Technology

Team Members

• Sanjay: Team Captain
• Hariharaprasad: Team Member
• Madhiamuthan: Team Member
• Nidish Kannan: Team Member

Future Enhancements

These are planned and not currently implemented:

• Radar-based vehicle detection.
• Camera-based AI detection of pedestrians, cyclists and animals.
• Fog and visibility monitoring.
• Solar charging and battery backup.
• Junction risk-ranking dashboard.
• Local phone notifications.
• Vehicle-to-Everything (V2X) integration.
• Improved false-trigger filtering and sensor-health monitoring.

Safety Disclaimer

RouteNode AI is an experimental educational prototype developed for a student hackathon.

It is intended for controlled demonstrations and must not be installed on public roads or connected to real traffic-control or enforcement systems without engineering validation, approvals and safety certification.

Its warnings are not a substitute for certified road-safety infrastructure.

RouteNode AI: Predict. Detect. Warn. Protect.
Team CIT | Chennai Institute of Technology
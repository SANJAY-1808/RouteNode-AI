RouteNode AI – Testing Plan

1. Introduction

This document describes the testing approach for the RouteNode AI software prototype.

The initial testing will focus on simulated vehicle data, arrival-time estimation, risk classification, and dashboard functionality.

2. Testing Objectives

- Verify vehicle data processing.
- Check arrival-time calculations.
- Evaluate basic risk classification.
- Verify communication between backend and dashboard.
- Check database operations.
- Identify errors and unexpected outputs.

3. Testing Scenarios

Test 1: Vehicle Detection Simulation

Input: Sample vehicle information.

Expected Result: The system should return vehicle ID, road, speed, and distance.

Test 2: Arrival-Time Estimation

Input: Vehicle speed and distance.

Expected Result: The system should calculate an estimated arrival time.

Test 3: Risk Analysis

Input: Arrival-time estimates from multiple vehicles.

Expected Result: The system should return a risk classification based on the configured simulation rules.

Test 4: Dashboard Connectivity

Input: Flask backend running.

Expected Result: The dashboard should retrieve and display vehicle and risk information.

Test 5: Backend Availability

Input: Access the "/health" endpoint.

Expected Result: The backend should return its online status when running correctly.

Test 6: Database Operations

Input: Vehicle and risk information.

Expected Result: The database should store records and allow them to be retrieved.

4. Testing Environment

Programming Language:

- Python

Backend:

- Flask

Frontend:

- HTML
- CSS
- JavaScript

Database:

- SQLite

Testing Mode:

- Software Simulation

5. Performance Evaluation

The following metrics will be considered during testing:

- Vehicle data processing success
- Arrival-time calculation correctness
- Risk classification consistency
- Dashboard response time
- API availability
- Database storage reliability

6. Current Testing Status

Testing is planned for the initial software prototype. Actual test results will be documented after executing the application.

No real-world traffic testing or hardware validation has been conducted at this stage.

7. Future Testing

- Camera-based vehicle detection testing
- Sensor integration testing
- Offline operation testing
- Hardware warning response testing
- Controlled prototype validation

8. Conclusion

The testing process will help evaluate the functionality and reliability of the RouteNode AI software prototype before progressing to hardware integration.

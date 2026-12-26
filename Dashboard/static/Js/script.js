async function loadDashboard() {
    try {
        const [vehicleResponse, riskResponse] = await Promise.all([
            fetch("/vehicles"),
            fetch("/risk")
        ]);

        if (!vehicleResponse.ok || !riskResponse.ok) {
            throw new Error("API request failed");
        }

        const vehicles = await vehicleResponse.json();
        const risk = await riskResponse.json();

        document.getElementById("vehicle-data").innerHTML =
            vehicles.map(vehicle => `
                <p><b>Vehicle ${vehicle.vehicle_id}</b></p>
                <p>Road: ${vehicle.road}</p>
                <p>Speed: ${vehicle.speed} km/h</p>
                <p>Distance: ${vehicle.distance} m</p>
                <hr>
            `).join("");

        document.getElementById("risk-level").innerHTML = `
            <h3>${risk.risk_level}</h3>
            <p>Arrival-time difference:
            ${risk.arrival_time_difference ?? "Unavailable"} seconds</p>
        `;

    } catch (error) {
        document.getElementById("vehicle-data").textContent =
            "Unable to load vehicle data.";

        document.getElementById("risk-level").textContent =
            "Risk analysis unavailable.";
    }
}

checkSystem();
loadDashboard();

setInterval(loadDashboard, 5000);
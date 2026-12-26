async function checkSystem() {
    try {
        const response = await fetch("/health");
        const data = await response.json();

        document.getElementById("system-status").textContent =
            "System: " + data.status.toUpperCase();

    } catch (error) {
        document.getElementById("system-status").textContent =
            "System: OFFLINE";
    }
}

checkSystem();

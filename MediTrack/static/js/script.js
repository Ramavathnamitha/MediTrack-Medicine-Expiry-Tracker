function createExpiryChart(data) {
    const canvas = document.getElementById("expiryChart");
    if (!canvas || typeof Chart === "undefined") return;

    new Chart(canvas, {
        type: "doughnut",
        data: {
            labels: data.labels,
            datasets: [{
                data: data.values,
                backgroundColor: ["#22a06b", "#f59e0b", "#ef4444"],
                borderWidth: 2,
                borderColor: "#ffffff"
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { position: "bottom" } },
            cutout: "65%"
        }
    });
}

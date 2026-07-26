console.log("Script Loaded");
let lastResult = null;

async function checkWebsite() {

    let url = document.getElementById("url").value;
    let upi = document.getElementById("upi").value;
    const now = new Date();

const scanTime = now.toLocaleString("en-IN", {
    day: "2-digit",
    month: "short",
    year: "numeric",
    hour: "2-digit",
    minute: "2-digit"
});

    if (url === "") {
        alert("Enter Website URL");
        return;
    }
document.getElementById("result").innerHTML = `
<div class="card">
    <h2>🔍 Analyzing Website...</h2>
    <p>Please wait a few seconds.</p>
</div>
`;
    try {

       let response = await fetch("http://127.0.0.1:5000/predict", {
    method: "POST",
    headers: {
        "Content-Type": "application/json"
    },
    body: JSON.stringify({
        url: url,
        upi: upi
    })
});

        let data = await response.json();
        lastResult = data;
        let color = data.prediction === "SAFE WEBSITE" ? "safe" : "fraud";
        let grade = "";

if (data.risk_score >= 95) {
    grade = "🟢 A+";
}
else if (data.risk_score >= 80) {
    grade = "🟢 A";
}
else if (data.risk_score >= 70) {
    grade = "🟡 B";
}
else if (data.risk_score >= 50) {
    grade = "🟠 C";
}
else {
    grade = "🔴 D";
}
        let scoreClass = "";

if (data.risk_score >= 80) {
    scoreClass = "score-safe";
}
else if (data.risk_score >= 50) {
    scoreClass = "score-medium";
}
else {
    scoreClass = "score-danger";
}

        document.getElementById("result").innerHTML = `
            <div class="card">
            <img
    src="https://www.google.com/s2/favicons?domain=${data.url}&sz=128"
    width="70"
    height="70"
    style="display:block;margin:auto;">

                <h2 class="${color}">${data.prediction}</h2>
                <hr>
        
                <p><b>Website:</b> ${data.url}</p>
                <p><b>Category:</b> ${data.category}</p>
                <p><b>🕒 Scan Time:</b> ${scanTime}</p>
                <p><b>HTTPS:</b> ${data.https ? "✅ Enabled" : "❌ Disabled"}</p>

<p><b>SSL:</b> ${data.ssl ? "✅ Valid" : "❌ Invalid"}</p>

<p><b>Suspicious Keyword:</b> ${data.suspicious_keyword ? "⚠ Yes" : "✅ No"}</p>

<p><b>UPI Valid:</b> ${data.upi_valid ? "✅ Yes" : "❌ No"}</p>

<p><b>UPI Suspicious:</b> ${data.upi_suspicious ? "⚠ Yes" : "✅ No"}</p>

<h2 class="${scoreClass}">
    Trust Score: ${data.risk_score}/100
</h2>

<h3>Security Grade: ${grade}</h3>

<div class="progress-container">
    <div class="progress-bar"
        style="
            width:${data.risk_score}%;
            background:${data.risk_score>=80?'green':data.risk_score>=50?'orange':'red'};
        ">
        ${data.risk_score}%
    </div>
</div>
<hr>

<h3>📋 Analysis</h3>

<ul>
${data.reasons.map(reason => `<li>${reason}</li>`).join("")}
</ul>

<h3>💡 Recommendation</h3>

<div class="${data.prediction === 'SAFE WEBSITE' ? 'recommend-safe' : 'recommend-danger'}">
    ${data.recommendation}
</div>
                
            </div>
        `;
        let table = document.querySelector("#historyTable tbody");

table.innerHTML += `
<tr>
    <td>${data.url}</td>
    <td>${data.risk_score}/100</td>
    <td>${data.prediction}</td>
</tr>
`;


// Save scan history
let history = JSON.parse(localStorage.getItem("scanHistory")) || [];

history.push({
    url: data.url,
    score: data.risk_score,
    result: data.prediction
});

localStorage.setItem("scanHistory", JSON.stringify(history));

// Update dashboard
updateDashboard();

    } catch (error) {
        console.error(error);
        alert("Error connecting to backend.");
    }
}

function downloadPDF() {

    if (!lastResult) {
        alert("Please analyze a website first.");
        return;
    }

    const { jsPDF } = window.jspdf;
    const doc = new jsPDF();

    doc.setFont("helvetica");
    doc.setFontSize(18);
    doc.text("UPI Trust Analyzer Report", 20, 20);

    doc.setFontSize(12);

    let y = 40;

    doc.text("Website: " + lastResult.url, 20, y);
    y += 10;
    
doc.text("Scan Time: " + new Date().toLocaleString(), 20, y);

    doc.text("Prediction: " + lastResult.prediction, 20, y);
    y += 10;

    doc.text("Trust Score: " + lastResult.risk_score + "/100", 20, y);
    y += 10;

    doc.text("HTTPS: " + (lastResult.https ? "Enabled" : "Disabled"), 20, y);
    y += 10;

    doc.text("SSL: " + (lastResult.ssl ? "Valid" : "Invalid"), 20, y);
    y += 10;

    doc.text("Domain Age: " + lastResult.domain_age + " Years", 20, y);
    y += 10;

    doc.text("Suspicious Keyword: " + (lastResult.suspicious_keyword ? "Yes" : "No"), 20, y);
    y += 15;

    doc.text("Recommendation:", 20, y);
    y += 10;

    doc.text(lastResult.recommendation, 20, y);

    doc.save("UPI_Trust_Report.pdf");
}

function handleEnter(event) {

    console.log("Key Pressed:", event.key);

    if (event.key === "Enter") {
        event.preventDefault();
        console.log("Enter Pressed");
        checkWebsite();
    }

}

function toggleTheme() {

    document.body.classList.toggle("dark");

    let btn = document.getElementById("themeBtn");

    if (document.body.classList.contains("dark")) {
        btn.innerHTML = "☀";
    } else {
        btn.innerHTML = "🌙";
    }

}

function handleEnter(event) {

    if (event.key === "Enter") {
        event.preventDefault();
        checkWebsite();
    }

}

async function scanQR() {

    let file = document.getElementById("qrImage").files[0];

    if (!file) {
        alert("Please select a QR image.");
        return;
    }

    let formData = new FormData();
    formData.append("file", file);

    try {

        let response = await fetch("https://upi-trust-analyzer.onrender.com/predict", {
            method: "POST",
            body: formData
        });

        let data = await response.json();

        if (data.success) {

            document.getElementById("upi").value = data.upi;

            alert("QR Scanned Successfully!");

        } else {

            alert(data.message);

        }

    } catch (error) {

        console.log(error);

        alert("Error scanning QR.");

    }

}


function updateDashboard() {

    let history = JSON.parse(localStorage.getItem("scanHistory")) || [];

    let total = history.length;
    let safe = 0;
    let risky = 0;
    let trustSum = 0;

    history.forEach(item => {

        if (item.result === "SAFE WEBSITE") {
            safe++;
        } else {
            risky++;
        }

        trustSum += Number(item.score);

    });

    document.getElementById("totalScans").innerText = total;
    document.getElementById("safeScans").innerText = safe;
    document.getElementById("riskScans").innerText = risky;

    let avg = total === 0 ? 0 : Math.round(trustSum / total);

    document.getElementById("avgScore").innerText = avg + "%";
}



function clearHistory() {

    // LocalStorage se history delete
    localStorage.removeItem("scanHistory");

    // Table clear
    let table = document.querySelector("#historyTable tbody");

    table.innerHTML = "";

    // Dashboard reset
    updateDashboard();

    alert("History Cleared Successfully!");

}




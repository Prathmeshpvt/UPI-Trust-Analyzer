alert("NEW SCRIPT LOADED");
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
        
       console.log(data);

alert(
    "AI Verdict: " + data.ai_verdict +
    "\nAI Summary: " + data.ai_summary +
    "\nAI Confidence: " + data.ai_confidence
);
        lastResult = data;
        let color = data.prediction === "SAFE WEBSITE" ? "safe" : "fraud";
        let grade = "";

        if (data.risk_score >= 95) {
            grade = "🟢 A+";
        } else if (data.risk_score >= 80) {
            grade = "🟢 A";
        } else if (data.risk_score >= 70) {
            grade = "🟡 B";
        } else if (data.risk_score >= 50) {
            grade = "🟠 C";
        } else {
            grade = "🔴 D";
        }

        let scoreClass = "";
        if (data.risk_score >= 80) {
            scoreClass = "score-safe";
        } else if (data.risk_score >= 50) {
            scoreClass = "score-medium";
        } else {
            scoreClass = "score-danger";
        }

        // Deduplicate lists using Set
        let overallReasons = [...new Set(data.overall_scam_reasons || [])];
        let analysisReasons = [...new Set(data.reasons || [])];
        let visualReasons = [...new Set(data.visual_reasons || [])];
        let aiReasons = [...new Set(data.ai_reasons || [])];

        document.getElementById("result").innerHTML = `
            <div class="card">
                <img src="https://www.google.com/s2/favicons?domain=${data.url}&sz=128"
                     width="70" height="70" style="display:block;margin:auto;">

                <h2 class="${color}">${data.prediction}</h2>
                <hr>
        
                <p><b>Website:</b> ${data.url}</p>
                <p><b>Category:</b> ${data.category}</p>
                <p><b>🏷 Brand Detected:</b> ${data.brand}</p>
                <p><b>🛡 Brand Status:</b> ${data.official_brand ? "✅ Official Website" : "🚨 Fake Brand Detected"}</p>
                <p><b>📢 Verification:</b> ${data.brand_message}</p>
                <p><b>🕒 Scan Time:</b> ${scanTime}</p>
                <p><b>HTTPS:</b> ${data.https ? "✅ Enabled" : "❌ Disabled"}</p>
                <p><b>SSL:</b> ${data.ssl ? "✅ Valid" : "❌ Invalid"}</p>
                <p><b>Suspicious Keyword:</b> ${data.suspicious_keyword ? "⚠ Yes" : "✅ No"}</p>

                <p><b>UPI Valid:</b> ${data.upi_valid ? "✅ Yes" : "❌ No"}</p>
                <p><b>UPI Suspicious:</b> ${data.upi_suspicious ? "⚠ Yes" : "✅ No"}</p>
                <p><b>🔐 Login Form:</b> ${data.login_form ? "✅ Found" : "❌ Not Found"}</p>
                <p><b>🔑 Password Field:</b> ${data.password_field ? "✅ Found" : "❌ Not Found"}</p>

                <p><b>🏢 Registrar:</b> ${data.registrar}</p>
                <p><b>🌍 Country:</b> ${data.country}</p>
                <p><b>📅 Domain Created:</b> ${data.creation_date}</p>
                <p><b>⏳ Domain Expiry:</b> ${data.expiry_date}</p>

                <h2 class="${scoreClass}">Trust Score: ${data.risk_score}/100</h2>
                <h3>Security Grade: ${grade}</h3>

                <div class="progress-container">
                    <div class="progress-bar"
                        style="width:${data.risk_score}%; background:${data.risk_score >= 80 ? 'green' : data.risk_score >= 50 ? 'orange' : 'red'};">
                        ${data.risk_score}%
                    </div>
                </div>
                <hr>
<p><b>🛡 Google Safe Browsing:</b>
${data.google_safe ? "✅ No Threat Found" : "🚨 Unsafe Website (Google Database)"}
</p>
                <p><b>🦠 VirusTotal:</b> ${data.virustotal_malicious ? `🚨 Detected by ${data.virustotal_count} Security Engines` : "✅ No Malware Detected"}</p>

                <h3>📝 OCR Extracted Text</h3>
                <h3>📄 HTML Title Analysis</h3>
                <p><strong>Page Title:</strong><br>${data.page_title ? data.page_title : "Not Found"}</p>
                <p><strong>Detected Brand:</strong> ${data.title_brand ? data.title_brand : "No Brand Detected"}</p>

                <div class="ocr-box">
                    ${data.ocr_text ? data.ocr_text : "No text detected"}
                </div>

                <h3>🏷 AI Brand Detection</h3>
                <div class="brand-box">
                    <p><strong>Detected Brand:</strong> ${data.ocr_brand ? data.ocr_brand : "No Brand Detected"}</p>
                    <p><strong>Status:</strong> ${data.brand_official ? "✅ Official Website" : "🚨 Possible Fake Website"}</p>
                    <p><strong>AI Message:</strong> ${data.brand_message}</p>
                </div>

                <h3>🖼 Logo Verification</h3>
                <div class="brand-box">
                    <p><strong>Detected Logo:</strong> ${data.logo_name ? data.logo_name : "No Logo Detected"}</p>
                    <p><strong>Similarity:</strong> ${data.logo_similarity}%</p>
                    <p><strong>Status:</strong> ${data.logo_official ? "✅ Official Logo" : "🚨 Possible Fake Logo"}</p>
                    <p><strong>Message:</strong> ${data.logo_message}</p>
                </div>

                <h3>🤖 AI Visual Threat Analysis</h3>
                <div class="payment-box">
                    <p><strong>Visual Risk:</strong> ${data.visual_risk}%</p>
                    <p><strong>Threat Level:</strong> ${data.visual_level}</p>
                    <p><strong>Detected Elements:</strong></p>
                    <ul>
                        ${visualReasons.length > 0 ? visualReasons.map(r => `<li>${r}</li>`).join("") : "<li>No suspicious visual elements found.</li>"}
                    </ul>
                </div>

                <h3>💳 Payment Phishing Analysis</h3>
                <div class="payment-box">
                    <p><strong>Payment Risk:</strong> ${data.payment_level}</p>
                    <p><strong>Payment Score:</strong> ${data.payment_score}%</p>
                    <p><strong>Detected Keywords:</strong></p>
                    <ul>
                        ${data.payment_keywords && data.payment_keywords.length > 0 ? data.payment_keywords.map(k => `<li>${k}</li>`).join("") : "<li>No Payment Scam Keywords Found</li>"}
                    </ul>
                </div>

                <h3>🧠 Payment Intent AI</h3>
                <div class="payment-box">
                    <p><strong>Intent:</strong> ${data.payment_intent}</p>
                    <p><strong>Confidence:</strong> ${data.payment_intent_score}%</p>
                    <p><strong>Reason:</strong> ${data.payment_intent_reason}</p>
                    <p><strong>Verdict:</strong> ${data.payment_intent === "LOW" ? "✅ Genuine Payment Website" : data.payment_intent === "MEDIUM" ? "⚠ Payment Request Found" : "🚨 Suspicious Payment Intent"}</p>
                </div>

                <h3>🚨 Overall Scam Probability</h3>
                <div class="payment-box">
                    <p><strong>Level:</strong> ${data.overall_scam_level}</p>
                    <p><strong>Score:</strong> ${data.overall_scam_score}%</p>
                    <ul>
                        ${overallReasons.length > 0 ? overallReasons.map(r => `<li>${r}</li>`).join("") : "<li>No major scam indicators found.</li>"}
                    </ul>
                </div>

                <h3>📋 Analysis</h3>
                <ul>
                    ${analysisReasons.map(reason => `<li>${reason}</li>`).join("")}
                </ul>
                
              <h3>🤖 AI Security Verdict</h3>

<div class="payment-box">

<p><strong>Verdict:</strong> ${data.ai_verdict}</p>

<p><strong>Summary:</strong> ${data.ai_summary}</p>

<p><strong>Confidence:</strong> ${data.ai_confidence}%</p>

<p><strong>AI Reasons:</strong></p>

<ul>
${data.ai_reasons.length ?
data.ai_reasons.map(r=>`<li>${r}</li>`).join("")
:
"<li>No AI Reason</li>"
}
</ul>

<p><strong>Explanation:</strong></p>

<ul>
${data.ai_explanation.length ?
data.ai_explanation.map(r=>`<li>${r}</li>`).join("")
:
"<li>No Explanation</li>"
}
</ul>

</div>

              


                <h3>📊 Website Reputation</h3>

<div class="payment-box">
    <p><strong>Reputation Score:</strong> ${data.reputation_score}/100</p>

    <p><strong>Reputation Level:</strong>
        ${data.reputation_level}
    </p>

    <p><strong>Total Scans:</strong>
        ${data.scan_count}
    </p>

    <p><strong>Average Trust:</strong>
        ${data.average_score}/100
    </p>

    <p><strong>Last Scan:</strong>
        ${data.last_scan}
    </p>

    <p><strong>Trend:</strong>
        ${data.trend}
    </p>
</div>

                <h3>💡 Recommendation</h3>
                <div class="${data.prediction === 'SAFE WEBSITE' ? 'recommend-safe' : 'recommend-danger'}">
                    ${data.recommendation}
                </div>

                ${data.official_site ? `
                    <h3>🌐 Official Website</h3>
                    <div class="recommend-safe">
                        <a href="${data.official_site}" target="_blank">${data.official_site}</a>
                    </div>
                ` : ""}
            </div>
        `;

        let table = document.querySelector("#historyTable tbody");
        if (table) {
            table.innerHTML += `
            <tr>
                <td>${data.url}</td>
                <td>${data.risk_score}/100</td>
                <td>${data.prediction}</td>
            </tr>
            `;
        }

        // Save scan history
        let history = JSON.parse(localStorage.getItem("scanHistory")) || [];
        history.push({
            url: data.url,
            score: data.risk_score,
            result: data.prediction
        });
        localStorage.setItem("scanHistory", JSON.stringify(history));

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
    y += 10;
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
    if (event.key === "Enter") {
        event.preventDefault();
        checkWebsite();
    }
}

function toggleTheme() {
    document.body.classList.toggle("dark");
    let btn = document.getElementById("themeBtn");
    if (btn) {
        if (document.body.classList.contains("dark")) {
            btn.innerHTML = "☀";
        } else {
            btn.innerHTML = "🌙";
        }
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

    let totalEl = document.getElementById("totalScans");
    let safeEl = document.getElementById("safeScans");
    let riskEl = document.getElementById("riskScans");
    let avgEl = document.getElementById("avgScore");

    if (totalEl) totalEl.innerText = total;
    if (safeEl) safeEl.innerText = safe;
    if (riskEl) riskEl.innerText = risky;

    let avg = total === 0 ? 0 : Math.round(trustSum / total);
    if (avgEl) avgEl.innerText = avg + "%";
}

function clearHistory() {
    localStorage.removeItem("scanHistory");
    let table = document.querySelector("#historyTable tbody");
    if (table) table.innerHTML = "";
    updateDashboard();
    alert("History Cleared Successfully!");
}
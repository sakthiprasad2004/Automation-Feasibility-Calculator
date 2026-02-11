function submitData() {
    fetch("http://127.0.0.1:5000/evaluate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            process_name: document.getElementById("process").value,
            manual_time: Number(document.getElementById("manualTime").value),
            frequency: Number(document.getElementById("frequency").value),
            error_rate: Number(document.getElementById("errorRate").value),
            complexity: Number(document.getElementById("complexity").value),
            maintenance_effort: Number(document.getElementById("maintenance").value),
            automation_effort: 40
        })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("result").innerHTML = `
            Manual Effort: ${data.manual_effort} hrs/month<br>
            ROI: ${data.roi} months<br>
            Risk Score: ${data.risk_score}<br>
            <span>${data.recommendation}</span>
        `;
    });
}

function loadTestCase(manual, freq, error, complexity, maintenance, name) {
    document.getElementById("process").value = name;
    document.getElementById("manualTime").value = manual;
    document.getElementById("frequency").value = freq;
    document.getElementById("errorRate").value = error;
    document.getElementById("complexity").value = complexity;
    document.getElementById("maintenance").value = maintenance;
}

function exportExcel() {
    window.open("http://127.0.0.1:5000/export");
}

function loadHistory() {
    fetch("http://127.0.0.1:5000/history")
    .then(res => res.json())
    .then(data => {
        let table = document.getElementById("historyTable");
        table.innerHTML = `
          <tr>
            <th>Process</th>
            <th>ROI</th>
            <th>Risk</th>
            <th>Recommendation</th>
          </tr>
        `;

        data.forEach(item => {
            table.innerHTML += `
              <tr>
                <td>${item.process}</td>
                <td>${item.roi}</td>
                <td>${item.risk}</td>
                <td>${item.recommendation}</td>
              </tr>
            `;
        });
    });
}



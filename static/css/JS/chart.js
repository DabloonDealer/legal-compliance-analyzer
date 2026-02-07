document.addEventListener("DOMContentLoaded", function () {
  const form = document.getElementById("upload-form");
  const fileInput = document.getElementById("file");
  const resultsContainer = document.getElementById("analysis-results");
  const chartCanvas = document.getElementById("complianceChart");
  let chart;

  form.addEventListener("submit", function (e) {
      e.preventDefault();

      const formData = new FormData();
      formData.append("file", fileInput.files[0]);

      fetch("/analyze", {
          method: "POST",
          body: formData,
      })
          .then((response) => response.json())
          .then((data) => {
              // Display suggestions
              resultsContainer.innerHTML = `
                  <h2>Compliance Score: ${data.compliance_score}%</h2>
                  <h3>Compliant Categories:</h3>
                  <ul>${data.compliant_categories.map(c => `<li>${c}</li>`).join('')}</ul>
                  <h3>Suggestions:</h3>
                  <ul>${data.suggestions.map(s => `<li>${s}</li>`).join('')}</ul>
              `;

              // Update Chart
              if (chart) {
                  chart.destroy();
              }

              chart = new Chart(chartCanvas, {
                  type: "doughnut",
                  data: {
                      labels: ["Compliant", "Non-Compliant"],
                      datasets: [{
                          label: "Compliance",
                          data: [data.compliance_score, 100 - data.compliance_score],
                          backgroundColor: ["#4CAF50", "#F44336"],
                          borderWidth: 1,
                      }]
                  },
                  options: {
                      responsive: true,
                      plugins: {
                          legend: {
                              position: "bottom"
                          },
                          title: {
                              display: true,
                              text: "Compliance Overview"
                          }
                      }
                  }
              });
          })
          .catch((error) => {
              console.error("Error:", error);
              resultsContainer.innerHTML = "<p>Error analyzing the document.</p>";
          });
  });
});

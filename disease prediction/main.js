function makePrediction() {
    const symptoms = [
        document.getElementById('symptom1').value,
        document.getElementById('symptom2').value,
        document.getElementById('symptom3').value,
        document.getElementById('symptom4').value,
        document.getElementById('symptom5').value
    ].filter(symptom => symptom !== "");

    fetch('/predict', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ symptoms: symptoms })
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById('dt-prediction').innerText = "Decision Tree: " + data["Decision Tree"];
        document.getElementById('rf-prediction').innerText = "Random Forest: " + data["Random Forest"];
        document.getElementById('nb-prediction').innerText = "Naive Bayes: " + data["Naive Bayes"];
    })
    .catch(error => console.error('Error:', error));
}

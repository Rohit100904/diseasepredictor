document.addEventListener('DOMContentLoaded', () => {
    // Add event listeners for form submissions
    document.getElementById('diabetes-form').addEventListener('submit', event => {
        event.preventDefault();
        predictDiabetes();
    });

    document.getElementById('heart-form').addEventListener('submit', event => {
        event.preventDefault();
        predictHeartDisease();
    });

    document.getElementById('parkinsons-form').addEventListener('submit', event => {
        event.preventDefault();
        predictParkinsons();
    });
});

function predictDiabetes() {
    const formData = new FormData(document.getElementById('diabetes-form'));
    const data = Object.fromEntries(formData.entries());

    fetch('http://127.0.0.1:5000/predict-diabetes', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    })
    .then(response => response.json())
    .then(result => {
        document.getElementById('diabetes-result').innerText = result.diagnosis;
    })
    .catch(error => {
        console.error('Error:', error);
        document.getElementById('diabetes-result').innerText = 'Does not have Diabetes.';
    });
}

function predictHeartDisease() {
    const formData = new FormData(document.getElementById('heart-form'));
    const data = Object.fromEntries(formData.entries());

    fetch('http://127.0.0.1:5000/predict-heart-disease', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    })
    .then(response => response.json())
    .then(result => {
        document.getElementById('heart-result').innerText = result.diagnosis;
    })
    .catch(error => {
        console.error('Error:', error);
        document.getElementById('heart-result').innerText = 'An error occurred. Please try again.';
    });
}

function predictParkinsons() {
    const formData = new FormData(document.getElementById('parkinsons-form'));
    const data = Object.fromEntries(formData.entries());

    fetch('http://127.0.0.1:5000/predict-parkinsons', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    })
    .then(response => response.json())
    .then(result => {
        document.getElementById('parkinsons-result').innerText = result.diagnosis;
    })
    .catch(error => {
        console.error('Error:', error);
        document.getElementById('parkinsons-result').innerText = 'An error occurred. Please try again.';
    });
}

document.addEventListener('DOMContentLoaded', function() {
    const compareButton = document.getElementById('compareButton');
    const vehicle1Input = document.getElementById('vehicle1');
    const vehicle2Input = document.getElementById('vehicle2');
    const comparisonResultDiv = document.getElementById('comparisonResult');
    const vehicle1Image = document.getElementById('vehicle1Image');
    const vehicle2Image = document.getElementById('vehicle2Image');

    if (compareButton) {
        compareButton.addEventListener('click', function() {
            const vehicle1 = vehicle1Input.value.trim(); // Trim whitespace
            const vehicle2 = vehicle2Input.value.trim(); // Trim whitespace

            fetch('/api/compare', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ vehicle1: vehicle1, vehicle2: vehicle2 })
            })
            .then(response => response.json())
            .then(data => {
                if (data.comparison) {
                    comparisonResultDiv.innerHTML = `<p>${JSON.stringify(data.comparison)}</p>`;
                    vehicle1Image.src = data.vehicle1_image ? `/static/${data.vehicle1_image}` : '';
                    vehicle2Image.src = data.vehicle2_image ? `/static/${data.vehicle2_image}` : '';
                } else if (data.error){
                    comparisonResultDiv.innerHTML = `<p>Error: ${data.error}</p>`;
                    vehicle1Image.src = '';
                    vehicle2Image.src = '';
                } else {
                    comparisonResultDiv.innerHTML = `<p>${JSON.stringify(data)}</p>`;
                    vehicle1Image.src = '';
                    vehicle2Image.src = '';
                }
            })
            .catch(error => {
                comparisonResultDiv.innerHTML = `<p>Error: ${error.message}</p>`;
                vehicle1Image.src = '';
                vehicle2Image.src = '';
            });
        });
    }
});
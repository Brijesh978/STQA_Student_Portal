document.getElementById('enrollment-form').addEventListener('submit', function(e) {
    e.preventDefault();
    const enrollment = document.getElementById('enrollment').value.trim();
    if (!enrollment) {
        showError('Please enter an enrollment number.');
        return;
    }

    fetch(`/api/student/${enrollment}`)
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                showError(data.error);
            } else {
                window.open(`/dashboard/${enrollment}`, '_blank');
            }
        })
        .catch(error => {
            showError('An error occurred. Please try again.');
            console.error('Error:', error);
        });
});

function showError(message) {
    document.getElementById('error').textContent = message;
    document.getElementById('error').style.display = 'block';
}
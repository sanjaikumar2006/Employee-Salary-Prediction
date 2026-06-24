const form = document.getElementById('salary-form');
const resultCard = document.getElementById('result-card');
const resultValue = document.getElementById('result-value');
const resultMessage = document.getElementById('result-message');

form.addEventListener('submit', async (event) => {
  event.preventDefault();

  const payload = {
    experience: document.getElementById('experience').value,
    education: document.getElementById('education').value,
    location: document.getElementById('location').value,
    currency: document.getElementById('currency').value,
  };

  resultCard.classList.remove('hidden');
  resultValue.textContent = 'Predicting…';
  resultMessage.textContent = 'Calculating your estimate now.';

  try {
    const response = await fetch('/predict', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    });

    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.error || 'Prediction failed.');
    }

    const currency = document.getElementById('currency').value;
    resultValue.textContent = new Intl.NumberFormat(undefined, {
      style: 'currency',
      currency: currency,
      maximumFractionDigits: 0,
    }).format(data.predicted_salary);
    resultMessage.textContent = data.message;
  } catch (error) {
    resultValue.textContent = 'Unavailable';
    resultMessage.textContent = error.message;
  }
});

async function generateQuote() {

    try {

        const response = await fetch('/get_quote');
        const data = await response.json();

        if (data.success) {

            document.getElementById('quote').innerText =
                `"${data.quote}"`;

            document.getElementById('author').innerText =
                `- ${data.author}`;

            loadHistory();
        }

    } catch (error) {
        console.log(error);
    }
}

async function loadHistory() {

    const response = await fetch('/history');
    const history = await response.json();

    const historyDiv =
        document.getElementById('history');

    historyDiv.innerHTML = '';

    history.forEach(item => {

        historyDiv.innerHTML += `
            <div class="history-item">
                <p>"${item.quote}"</p>
                <small>- ${item.author}</small>
            </div>
        `;
    });
}

async function clearHistory() {

    await fetch('/clear_history');

    document.getElementById('history').innerHTML = '';

    document.getElementById('quote').innerText =
        'Click "Generate Quote" to get started.';

    document.getElementById('author').innerText = '';
}

window.onload = loadHistory;
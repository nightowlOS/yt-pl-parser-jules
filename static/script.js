document.getElementById('playlist-form').addEventListener('submit', async function(event) {
    event.preventDefault();
    const url = document.getElementById('playlist-url').value;
    const summariesContainer = document.getElementById('summaries-container');
    summariesContainer.innerHTML = '<p>Loading...</p>';

    try {
        const response = await fetch('/summarize', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ playlist_url: url }),
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.error || 'An error occurred.');
        }

        const data = await response.json();
        displaySummaries(data.summaries);

    } catch (error) {
        summariesContainer.innerHTML = `<p style="color: red;">Error: ${error.message}</p>`;
    }
});

function displaySummaries(summaries) {
    const summariesContainer = document.getElementById('summaries-container');
    summariesContainer.innerHTML = '';

    if (summaries.length === 0) {
        summariesContainer.innerHTML = '<p>No summaries could be generated. Please check the playlist URL.</p>';
        return;
    }

    summaries.forEach(summary => {
        const summaryElement = document.createElement('div');
        summaryElement.className = 'summary';

        let content = `<h2>${summary.title}</h2>`;
        if (summary.error) {
            content += `<p style="color: red;">${summary.error}</p>`;
        } else {
            content += '<h3>Paragraph Summary</h3>';
            content += `<p>${summary.paragraph_summary}</p>`;
            content += '<h3>Bullet Points</h3>';
            content += '<ul>';
            summary.bullet_summary.forEach(point => {
                content += `<li>${point}</li>`;
            });
            content += '</ul>';
        }
        summaryElement.innerHTML = content;
        summariesContainer.appendChild(summaryElement);
    });

    // Add export button
    const exportButton = document.createElement('button');
    exportButton.textContent = 'Export Summaries';
    exportButton.onclick = () => exportSummaries(summaries);
    summariesContainer.appendChild(exportButton);
}

async function exportSummaries(summaries) {
    try {
        const response = await fetch('/export', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ summaries: summaries }),
        });

        if (!response.ok) {
            throw new Error('Failed to export summaries.');
        }

        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.style.display = 'none';
        a.href = url;
        a.download = 'summaries.txt';
        document.body.appendChild(a);
        a.click();
        window.URL.revokeObjectURL(url);

    } catch (error) {
        alert(error.message);
    }
}

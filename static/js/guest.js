fetch('/connect/guest_display')
    .then(r => r.json())
    .then(data => {
        document.getElementById('table_number').innerText = data.table_number;
    });

function callWaiter() {
    fetch('/call_waiter', { method: 'POST' })
        .then(r => r.json())
        .then(data => {
            alert('Официант вызван!');
        });
}
const socket = io();
const table = document.getElementById('packetTable');

socket.on('new_packet', (packet) => {
    const row = document.createElement('tr');
    row.innerHTML = `
        <td>${packet.time}</td>
        <td>${packet.src}</td>
        <td>${packet.dst}</td>
        <td>${packet.protocol}</td>
        <td>${packet.length}</td>
    `;
    table.prepend(row);

    if (table.rows.length > 20) {
        table.deleteRow(20);
    }
});

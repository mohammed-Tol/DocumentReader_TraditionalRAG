document.addEventListener('DOMContentLoaded', () => {
    let filePath = null;

    document.querySelectorAll(".drop-zone").forEach(dropZone => {
        const input = dropZone.querySelector(".drop-zone__input");

        dropZone.addEventListener("click", () => input.click());

        input.addEventListener("change", () => {
            if (input.files.length) updateThumbnail(dropZone, input.files[0]);
        });

        dropZone.addEventListener("dragover", (e) => {
            e.preventDefault();
            dropZone.classList.add("drop-zone--over");
        });

        ["dragleave", "dragend"].forEach(type => {
            dropZone.addEventListener(type, () => dropZone.classList.remove("drop-zone--over"));
        });

        dropZone.addEventListener("drop", (e) => {
            e.preventDefault();
            if (e.dataTransfer.files.length) {
                input.files = e.dataTransfer.files;
                updateThumbnail(dropZone, e.dataTransfer.files[0]);
            }
            dropZone.classList.remove("drop-zone--over");
        });
    });

    function updateThumbnail(dropZone, file) {
        const prompt = dropZone.querySelector(".drop-zone__prompt");
        if (prompt) prompt.textContent = file.name;
    }

    document.getElementById('uploadForm').onsubmit = async function(e) {
        e.preventDefault();
        const fileInput = document.getElementById('fileInput');
        if (!fileInput.files.length) {
            alert('Select a file first');
            return;
        }
        const formData = new FormData();
        formData.append('file', fileInput.files[0]);

        const res = await fetch('/upload', { method: 'POST', body: formData });
        const data = await res.json();
        if (res.ok) filePath = data.filename || null;
        alert(data.message || data.error);
    };

    document.getElementById('sendBtn').onclick = async function() {
        const msg = document.getElementById('userMessage').value;
        if (!msg) return;
        const res = await fetch('/chat', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ message: msg, file: filePath })
        });
        const data = await res.json();
        const chatArea = document.getElementById('chatArea');
        chatArea.innerHTML += `<div class="message"><b>You:</b> ${escapeHtml(msg)}</div>`;
        chatArea.innerHTML += `<div class="message"><b>Bot:</b> ${escapeHtml(data.response)}</div>`;
        document.getElementById('userMessage').value = '';
        chatArea.scrollTop = chatArea.scrollHeight;
    };

    function escapeHtml(s) {
        return s.replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c]);
    }
});
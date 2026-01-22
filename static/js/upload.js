document.addEventListener("DOMContentLoaded", () => {

    const fileInput = document.getElementById("fileInput");
    const dropZone = document.getElementById("dropZone");
    const uploadIcon = document.getElementById("uploadIcon");
    const uploadText = document.getElementById("uploadText");
    const fileName = document.getElementById("fileName");

    if (!fileInput) return;

    fileInput.addEventListener("change", () => {
        if (fileInput.files.length === 0) return;

        const file = fileInput.files[0];

        // Visual state change
        uploadIcon.textContent = "✅";
        uploadText.innerHTML = "<strong>Dataset ready</strong>";
        fileName.textContent = file.name;
        fileName.style.display = "block";

        dropZone.classList.add("file-selected");
    });

});

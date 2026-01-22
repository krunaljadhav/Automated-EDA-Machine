document.addEventListener("DOMContentLoaded", function () {

    const checkboxes = document.querySelectorAll(
        ".side-panel input[type='checkbox']"
    );
    const plots = document.querySelectorAll(".plot-box");
    const emptyState = document.getElementById("emptyState");

    const selectAllBtn = document.getElementById("selectAll");
    const clearAllBtn = document.getElementById("clearAll");

    // ===============================
    // Update plots visibility
    // ===============================
    function updatePlots() {
        let anyVisible = false;

        plots.forEach(plot => {
            plot.style.display = "none";
        });

        checkboxes.forEach(cb => {
            if (!cb.checked) return;

            const type = cb.dataset.filter;

            plots.forEach(plot => {
                if (plot.dataset.type === type) {
                    plot.style.display = "block";
                    anyVisible = true;
                }
            });
        });

        if (emptyState) {
            emptyState.style.display = anyVisible ? "none" : "block";
        }
    }

    // ===============================
    // Checkbox change
    // ===============================
    checkboxes.forEach(cb => {
        cb.addEventListener("change", updatePlots);
    });

    // ===============================
    // Select All (PREVENT FORM SUBMIT)
    // ===============================
    if (selectAllBtn) {
        selectAllBtn.addEventListener("click", function (e) {
            e.preventDefault();
            checkboxes.forEach(cb => cb.checked = true);
            updatePlots();
        });
    }

    // ===============================
    // Clear All (PREVENT FORM SUBMIT)
    // ===============================
    if (clearAllBtn) {
        clearAllBtn.addEventListener("click", function (e) {
            e.preventDefault();
            checkboxes.forEach(cb => cb.checked = false);
            updatePlots();
        });
    }

    // Initial render
    updatePlots();
});

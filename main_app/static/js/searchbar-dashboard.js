document.addEventListener("DOMContentLoaded", () => {
    const searchInput = document.getElementById("competitionSearch");
    const filterToggleBtn = document.getElementById("filterToggleBtn");
    const filterMenu = document.getElementById("filterMenu");
    const filterOptions = document.querySelectorAll(".filter-option");
    const tableBody = document.getElementById("competitionsTableBody");

    if (!searchInput || !tableBody) return;

    const rows = Array.from(tableBody.querySelectorAll("tr[data-status]"));
    let activeStatus = "all";

    function applyFilters() {
        const query = searchInput.value.trim().toLowerCase();

        rows.forEach((row) => {
            const rowText = row.textContent.toLowerCase();
            const rowStatus = row.getAttribute("data-status");

            const matchesSearch = rowText.includes(query);
            const matchesStatus = activeStatus === "all" || rowStatus === activeStatus;

            row.style.display = matchesSearch && matchesStatus ? "" : "none";
        });
    }

    // Live search
    searchInput.addEventListener("input", applyFilters);

    // Toggle filter menu
    filterToggleBtn.addEventListener("click", (e) => {
        e.stopPropagation();
        filterMenu.classList.toggle("show");
    });

    // Select filter option
    filterOptions.forEach((option) => {
        option.addEventListener("click", () => {
            filterOptions.forEach((btn) => btn.classList.remove("active"));
            option.classList.add("active");
            activeStatus = option.getAttribute("data-status");
            filterMenu.classList.remove("show");
            applyFilters();
        });
    });

    // Close dropdown when clicking outside
    document.addEventListener("click", () => {
        filterMenu.classList.remove("show");
    });
});
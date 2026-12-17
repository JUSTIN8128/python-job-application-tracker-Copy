
function searchJobs() {
    filterJobs();
}

function filterJobs() {
    let searchInput = document.getElementById("searchInput");
    let statusFilter = document.getElementById("statusFilter");

    let searchValue = searchInput.value.toLowerCase();
    let statusValue = statusFilter.value.toLowerCase();

    let rows = document.querySelectorAll("table tbody tr");

    rows.forEach(function(row) {
        if (row.cells.length < 5) {
            row.style.display = "";
            return;
        }

        let company = row.cells[0].textContent.toLowerCase();
        let role = row.cells[1].textContent.toLowerCase();
        let status = row.cells[3].textContent.trim().toLowerCase();

        let matchesSearch =
            company.includes(searchValue) ||
            role.includes(searchValue);

        let matchesStatus =
            statusValue === "" || status === statusValue;

        row.style.display =
            matchesSearch && matchesStatus ? "" : "none";
    });
}

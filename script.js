function deleteRecord() {
    return confirm("Are you sure you want to delete this patient record?");
}

function searchPatient() {
    let input = document.getElementById("search").value.toLowerCase();
    let table = document.getElementById("patientTable");
    let rows = table.getElementsByTagName("tr");

    for (let i = 1; i < rows.length; i++) {
        let name = rows[i].getElementsByTagName("td")[1];

        if (name) {
            let text = name.textContent || name.innerText;

            if (text.toLowerCase().indexOf(input) > -1) {
                rows[i].style.display = "";
            } else {
                rows[i].style.display = "none";
            }
        }
    }
}

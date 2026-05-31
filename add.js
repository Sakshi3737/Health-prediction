document.getElementById("patientForm").addEventListener("submit", function(event){

    let glucose = parseFloat(document.getElementById("glucose").value);
    let haemoglobin = parseFloat(document.getElementById("haemoglobin").value);
    let cholesterol = parseFloat(document.getElementById("cholesterol").value);

    if(glucose < 0 || haemoglobin < 0 || cholesterol < 0){
        alert("Health values cannot be negative.");
        event.preventDefault();
        return;
    }

    alert("Patient record saved successfully!");
});

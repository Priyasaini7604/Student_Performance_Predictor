function predictResult() {
    let studytime = document.getElementById("studytime").value;
    let absences = document.getElementById("absences").value;
    let g1 = document.getElementById("g1").value;
    let g2 = document.getElementById("g2").value;

    let output = document.getElementById("output");

    if (studytime === "" || absences === "" || g1 === "" || g2 === "") {
        output.innerHTML = "Please fill all fields.";
        output.style.background = "#ffdddd";
        output.style.color = "#721c24";
        return;
    }

    fetch("/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            studytime: studytime,
            absences: absences,
            G1: g1,
            G2: g2
        })
    })
    .then(response => response.json())
    .then(data => {
        output.innerHTML = data.result + "<br>" + data.message;

        if (data.result === "Pass") {
            output.style.background = "#d4edda";
            output.style.color = "#155724";
        } else {
            output.style.background = "#f8d7da";
            output.style.color = "#721c24";
        }
    })
    .catch(error => {
        output.innerHTML = "Error occurred.";
    });
}
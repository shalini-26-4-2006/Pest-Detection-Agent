async function predictDisease() {

    const image = document.getElementById("image").files[0];

    if (!image) {
        alert("Please choose an image.");
        return;
    }

    const formData = new FormData();
    formData.append("image", image);

    document.getElementById("result").innerHTML = "⏳ Predicting...";

    try {

        const response = await fetch("/predict", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        document.getElementById("result").innerHTML =
            "<pre>" + data.result + "</pre>";

    } catch (error) {

        document.getElementById("result").innerHTML =
            "❌ Error while predicting.";

    }
}
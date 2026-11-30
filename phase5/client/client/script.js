async function submitFeatures(event) {
    event.preventDefault(); 

    const features = {
        budget: parseFloat(document.getElementById("budget").value) || 0,
        genres: document.getElementById("genres").value.trim() || "", // Get ge
        spoken_languages: document.getElementById("spoken_languages").value.trim() || "", 
        popularity: parseFloat(document.getElementById("popularity").value) || 0,
        production_countries: document.getElementById("production_countries").value.trim() || "", 
        production_companies_number: parseInt(document.getElementById("production_companies_number").value) || 0,
        spoken_languages_number: parseInt(document.getElementById("spoken_languages_number").value) || 0, 
        production_countries_number: parseInt(document.getElementById("production_countries_number").value) || 0,
        release_date: document.getElementById("release_date").value.trim(), 
        revenue: parseFloat(document.getElementById("revenue").value) || 0, 
        status: document.getElementById("status").value.trim(), 
        runtime: parseFloat(document.getElementById("runtime").value) || 0, 
        vote_count: parseInt(document.getElementById("vote_count").value) || 0, 
    };

    const featureArray = Object.values(features);

    try {
        const server_url = "http://127.0.0.1:5001/predict"; 
        const response = await fetch(server_url, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ features: featureArray }),
        });

        const result = await response.json();

        if (response.ok) {
            document.getElementById("result").innerText = `Prediction: ${result.prediction}`;
        } else {
            document.getElementById("result").innerText = `Error: ${result.error}`;
        }
    } catch (error) {
        document.getElementById("result").innerText = `Error: ${error.message}`;
    }
}

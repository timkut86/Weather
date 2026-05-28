const searchInput = document.getElementById("search");

const town = document.getElementById("town");
const temp = document.getElementById("t");
const humidity = document.getElementById("h");
const wind = document.getElementById("w");
const weatherText = document.getElementById("wt-p");
const weatherImg = document.getElementById("wt-img");

// функция получения погоды
async function getWeather(city) {
    try {
        const response = await fetch(`/weather?city=${city}`);
        console.log("STATUS:", response.status);

        const data = await response.json();
        console.log("DATA:", data);

        if (data.error) {
            alert("City not found");
            return;
        }

        // обновляем HTML
        town.textContent = `${data.city}, ${data.country}`;
        temp.textContent = `${data.temperature} °C`;
        humidity.textContent = `${data.humidity} %`;
        wind.textContent = `${data.wind_speed} m/s`;
        weatherText.textContent = data.weather_description;
        weatherImg.src = `../static/img/${data.weather_description}.svg`

    } catch (err) {
        console.error(err);
        alert("Error loading weather");
    }
}

// при нажатии Enter
searchInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter") {
        getWeather(searchInput.value);
    }
});

// загрузка по умолчанию
window.onload = () => {
    getWeather(searchInput.value);
};
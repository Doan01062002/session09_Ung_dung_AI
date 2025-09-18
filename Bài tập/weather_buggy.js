// Đoạn code bị lỗi ban đầu
async function getWeather(city) {
  const apiKey = 'YOUR_API_KEY'; // Giả sử API key đã có
  const response = fetch(`https://api.openweathermap.org/data/2.5/weather?q=${city}&appid=${apiKey}`);
  const data = response.json();
  
  // Lỗi xảy ra ở dòng dưới
  const temperature = data.main.temp - 273.15; 
  document.getElementById('weather-info').innerText = `Temperature in ${city}: ${temperature}°C`;
}

getWeather('Hanoi');
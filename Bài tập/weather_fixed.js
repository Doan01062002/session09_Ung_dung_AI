// Đoạn code đã được sửa lỗi bởi AI
async function getWeather(city) {
  const apiKey = 'YOUR_API_KEY'; // Giả sử API key đã có
  
  try {
    // Sửa lỗi 1: Thêm await cho fetch
    const response = await fetch(`https://api.openweathermap.org/data/2.5/weather?q=${city}&appid=${apiKey}`);
    
    // Kiểm tra response status
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    
    // Sửa lỗi 2: Thêm await cho json()
    const data = await response.json();
    
    // Sửa lỗi 3: Validation data structure trước khi truy cập
    if (!data || !data.main || typeof data.main.temp !== 'number') {
      throw new Error('Invalid data structure received from API');
    }
    
    // Tính nhiệt độ Celsius
    const temperature = (data.main.temp - 273.15).toFixed(1);
    
    // Kiểm tra element tồn tại trước khi update
    const weatherElement = document.getElementById('weather-info');
    if (weatherElement) {
      weatherElement.innerText = `Temperature in ${city}: ${temperature}°C`;
    } else {
      console.error('Element with id "weather-info" not found');
    }
    
    // Trả về data để có thể sử dụng ở nơi khác
    return {
      success: true,
      temperature: parseFloat(temperature),
      city: city,
      fullData: data
    };
    
  } catch (error) {
    console.error('Error fetching weather data:', error.message);
    
    // Hiển thị lỗi cho user
    const weatherElement = document.getElementById('weather-info');
    if (weatherElement) {
      weatherElement.innerText = `Error: Unable to fetch weather data for ${city}`;
    }
    
    return {
      success: false,
      error: error.message,
      city: city
    };
  }
}

// Improved version với additional features
async function getWeatherImproved(city) {
  const apiKey = 'YOUR_API_KEY';
  
  // Input validation
  if (!city || typeof city !== 'string' || city.trim().length === 0) {
    throw new Error('City name is required and must be a non-empty string');
  }
  
  // Loading state
  const weatherElement = document.getElementById('weather-info');
  if (weatherElement) {
    weatherElement.innerText = 'Loading weather data...';
  }
  
  try {
    const response = await fetch(
      `https://api.openweathermap.org/data/2.5/weather?q=${encodeURIComponent(city.trim())}&appid=${apiKey}`,
      {
        method: 'GET',
        headers: {
          'Content-Type': 'application/json',
        },
        // Timeout after 10 seconds
        signal: AbortSignal.timeout(10000)
      }
    );
    
    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.message || `API Error: ${response.status} - ${response.statusText}`);
    }
    
    const data = await response.json();
    
    // Comprehensive data validation
    if (!data || 
        typeof data !== 'object' || 
        !data.main || 
        typeof data.main.temp !== 'number' ||
        !data.name) {
      throw new Error('Invalid weather data received from API');
    }
    
    // Convert and format temperature
    const tempCelsius = (data.main.temp - 273.15).toFixed(1);
    const feelsLike = (data.main.feels_like - 273.15).toFixed(1);
    const humidity = data.main.humidity;
    const description = data.weather?.[0]?.description || 'No description';
    
    // Rich display
    if (weatherElement) {
      weatherElement.innerHTML = `
        <div class="weather-info">
          <h3>Weather in ${data.name}</h3>
          <p><strong>Temperature:</strong> ${tempCelsius}°C</p>
          <p><strong>Feels like:</strong> ${feelsLike}°C</p>
          <p><strong>Humidity:</strong> ${humidity}%</p>
          <p><strong>Description:</strong> ${description}</p>
        </div>
      `;
    }
    
    return {
      success: true,
      city: data.name,
      temperature: parseFloat(tempCelsius),
      feelsLike: parseFloat(feelsLike),
      humidity: humidity,
      description: description,
      rawData: data
    };
    
  } catch (error) {
    console.error('Weather API Error:', error);
    
    let errorMessage = 'Unable to fetch weather data';
    if (error.name === 'TimeoutError') {
      errorMessage = 'Request timed out. Please try again.';
    } else if (error.message.includes('404')) {
      errorMessage = `City "${city}" not found`;
    } else if (error.message.includes('API')) {
      errorMessage = error.message;
    }
    
    if (weatherElement) {
      weatherElement.innerHTML = `<div class="error">Error: ${errorMessage}</div>`;
    }
    
    return {
      success: false,
      error: errorMessage,
      city: city
    };
  }
}

// Usage examples
async function testWeatherFunctions() {
  try {
    console.log('Testing basic fixed version...');
    const result1 = await getWeather('Hanoi');
    console.log('Basic result:', result1);
    
    console.log('Testing improved version...');
    const result2 = await getWeatherImproved('Ho Chi Minh City');
    console.log('Improved result:', result2);
    
    console.log('Testing error case...');
    const result3 = await getWeatherImproved('NonExistentCity123');
    console.log('Error case result:', result3);
    
  } catch (error) {
    console.error('Test error:', error);
  }
}

// Uncomment to test
// testWeatherFunctions();
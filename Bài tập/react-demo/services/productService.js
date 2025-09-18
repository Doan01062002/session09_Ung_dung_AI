// productService.js - Service để gọi API lấy dữ liệu sản phẩm
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:3001/api';

export const fetchProducts = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/products`);
    
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    
    const data = await response.json();
    return data.products || data;
  } catch (error) {
    console.error('Error fetching products:', error);
    // Return mock data for demo purposes
    return [
      {
        id: 1,
        name: 'Laptop Gaming',
        price: 1200,
        image: '/images/laptop.jpg',
        description: 'High-performance gaming laptop',
        category: 'Electronics'
      },
      {
        id: 2,
        name: 'Wireless Headphones',
        price: 150,
        image: '/images/headphones.jpg',
        description: 'Premium wireless headphones',
        category: 'Audio'
      },
      {
        id: 3,
        name: 'Smartphone',
        price: 800,
        image: '/images/phone.jpg',
        description: 'Latest smartphone with great camera',
        category: 'Electronics'
      }
    ];
  }
};

export const fetchProductsByCategory = async (category) => {
  try {
    const response = await fetch(`${API_BASE_URL}/products?category=${category}`);
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    const data = await response.json();
    return data.products || data;
  } catch (error) {
    console.error('Error fetching products by category:', error);
    throw error;
  }
};
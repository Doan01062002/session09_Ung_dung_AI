// Demo script để test integration
import React from 'react';
import ReactDOM from 'react-dom';
import ProductListPage from './ProductListPage_Enhanced';
import './demo-styles.css';

// Mock data cho demo
const mockProducts = [
  {
    id: 1,
    name: 'MacBook Pro 16"',
    price: 2499,
    image: '/images/macbook.jpg',
    description: 'Powerful laptop for professionals',
    category: 'Electronics'
  },
  {
    id: 2,
    name: 'iPhone 14 Pro',
    price: 999,
    image: '/images/iphone.jpg',
    description: 'Latest iPhone with Pro camera system',
    category: 'Electronics'
  },
  {
    id: 3,
    name: 'Sony WH-1000XM4',
    price: 350,
    image: '/images/sony-headphones.jpg',
    description: 'Industry-leading noise canceling headphones',
    category: 'Audio'
  },
  {
    id: 4,
    name: 'iPad Air',
    price: 599,
    image: '/images/ipad.jpg',
    description: 'Powerful and versatile iPad',
    category: 'Electronics'
  },
  {
    id: 5,
    name: 'Apple Watch Series 8',
    price: 399,
    image: '/images/apple-watch.jpg',
    description: 'Advanced health and fitness features',
    category: 'Wearables'
  },
  {
    id: 6,
    name: 'AirPods Pro 2',
    price: 249,
    image: '/images/airpods.jpg',
    description: 'Wireless earbuds with active noise cancellation',
    category: 'Audio'
  },
  {
    id: 7,
    name: 'Dell XPS 13',
    price: 1299,
    image: '/images/dell-xps.jpg',
    description: 'Ultra-portable premium laptop',
    category: 'Electronics'
  },
  {
    id: 8,
    name: 'Samsung Galaxy S23',
    price: 799,
    image: '/images/samsung-s23.jpg',
    description: 'Flagship Android smartphone',
    category: 'Electronics'
  }
];

// Override fetch để sử dụng mock data
const originalFetch = window.fetch;
window.fetch = async (url) => {
  if (url.includes('/api/products')) {
    // Simulate API delay
    await new Promise(resolve => setTimeout(resolve, 500));
    
    return {
      ok: true,
      json: async () => ({ products: mockProducts })
    };
  }
  
  return originalFetch(url);
};

// Demo App
const DemoApp = () => {
  return (
    <div className="demo-app">
      <header className="demo-header">
        <h1>🛒 E-Commerce Product Listing Demo</h1>
        <p>Demonstrating AI-powered feature integration: Price Range Filter</p>
        <div className="demo-features">
          <span className="feature">✅ Search Products</span>
          <span className="feature">✅ Sort by Name/Price</span>
          <span className="feature">✅ Price Range Filter</span>
          <span className="feature">✅ Responsive Design</span>
        </div>
      </header>
      
      <main className="demo-main">
        <ProductListPage />
      </main>
      
      <footer className="demo-footer">
        <p>This demo shows how AI can help integrate new features into existing React codebases efficiently.</p>
        <div className="ai-prompts-used">
          <h3>AI Prompts Used:</h3>
          <ul>
            <li>📋 "Analyze component structure and data flow"</li>
            <li>🔧 "Add price range filtering without breaking existing functionality"</li>
            <li>🎨 "Create reusable PriceRangeSlider component with accessibility"</li>
            <li>📱 "Ensure responsive design and consistent styling"</li>
          </ul>
        </div>
      </footer>
    </div>
  );
};

// Render the demo
ReactDOM.render(<DemoApp />, document.getElementById('root'));

console.log('=== REACT INTEGRATION DEMO ===');
console.log('This demo shows how AI assists with:');
console.log('1. Understanding existing codebase structure');
console.log('2. Adding new features without breaking existing functionality');
console.log('3. Creating reusable components');
console.log('4. Maintaining code quality and consistency');
console.log('5. Following React best practices');

export default DemoApp;
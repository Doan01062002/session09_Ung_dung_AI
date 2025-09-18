// ProductListPage.js - Phiên bản đã thêm price filter
import React, { useState, useEffect } from 'react';
import './ProductListPage.css';
import ProductCard from './components/ProductCard';
import LoadingSpinner from './components/LoadingSpinner';
import ErrorMessage from './components/ErrorMessage';
import PriceRangeSlider from './components/PriceRangeSlider';
import { fetchProducts } from '../services/productService';

const ProductListPage = () => {
  // States quản lý dữ liệu và trạng thái
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [searchTerm, setSearchTerm] = useState('');
  const [sortBy, setSortBy] = useState('name');
  
  // NEW: State cho price filtering
  const [priceRange, setPriceRange] = useState({ min: 0, max: 2000 });
  const [selectedPriceRange, setSelectedPriceRange] = useState({ min: 0, max: 2000 });

  // Effect để load dữ liệu sản phẩm khi component mount
  useEffect(() => {
    loadProducts();
  }, []);

  // NEW: Effect để update price range khi products thay đổi
  useEffect(() => {
    if (products.length > 0) {
      const prices = products.map(p => p.price);
      const minPrice = Math.min(...prices);
      const maxPrice = Math.max(...prices);
      
      setPriceRange({ min: minPrice, max: maxPrice });
      setSelectedPriceRange({ min: minPrice, max: maxPrice });
    }
  }, [products]);

  const loadProducts = async () => {
    try {
      setLoading(true);
      setError(null);
      const data = await fetchProducts();
      setProducts(data);
    } catch (err) {
      setError('Failed to load products. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  // NEW: Handler để update selected price range
  const handlePriceRangeChange = (newRange) => {
    setSelectedPriceRange(newRange);
  };

  // NEW: Reset filters function
  const resetFilters = () => {
    setSearchTerm('');
    setSortBy('name');
    setSelectedPriceRange({ min: priceRange.min, max: priceRange.max });
  };

  // UPDATED: Filter và sort products với price range
  const filteredProducts = products
    .filter(product => {
      // Existing search filter
      const matchesSearch = product.name.toLowerCase().includes(searchTerm.toLowerCase());
      
      // NEW: Price range filter
      const matchesPrice = product.price >= selectedPriceRange.min && 
                          product.price <= selectedPriceRange.max;
      
      return matchesSearch && matchesPrice;
    })
    .sort((a, b) => {
      switch (sortBy) {
        case 'price':
          return a.price - b.price;
        case 'price-desc':
          return b.price - a.price;
        case 'name':
        default:
          return a.name.localeCompare(b.name);
      }
    });

  if (loading) return <LoadingSpinner />;
  if (error) return <ErrorMessage message={error} onRetry={loadProducts} />;

  return (
    <div className="product-list-page">
      <header className="page-header">
        <h1>Products</h1>
        
        {/* UPDATED: Enhanced controls section */}
        <div className="controls">
          <div className="search-section">
            <input
              type="text"
              placeholder="Search products..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="search-input"
            />
          </div>

          {/* NEW: Price range filter section */}
          <div className="price-filter-section">
            <PriceRangeSlider
              min={priceRange.min}
              max={priceRange.max}
              selectedMin={selectedPriceRange.min}
              selectedMax={selectedPriceRange.max}
              onChange={handlePriceRangeChange}
            />
          </div>

          <div className="sort-section">
            <select
              value={sortBy}
              onChange={(e) => setSortBy(e.target.value)}
              className="sort-select"
            >
              <option value="name">Sort by Name</option>
              <option value="price">Sort by Price (Low to High)</option>
              <option value="price-desc">Sort by Price (High to Low)</option>
            </select>
          </div>

          {/* NEW: Reset filters button */}
          <button 
            onClick={resetFilters}
            className="reset-filters-btn"
          >
            Reset Filters
          </button>
        </div>

        {/* NEW: Filter summary */}
        <div className="filter-summary">
          <span className="results-count">
            {filteredProducts.length} of {products.length} products
          </span>
          {(searchTerm || 
            selectedPriceRange.min !== priceRange.min || 
            selectedPriceRange.max !== priceRange.max) && (
            <span className="active-filters">
              • Filters active
              {searchTerm && ` • Search: "${searchTerm}"`}
              {(selectedPriceRange.min !== priceRange.min || 
                selectedPriceRange.max !== priceRange.max) && 
                ` • Price: $${selectedPriceRange.min} - $${selectedPriceRange.max}`}
            </span>
          )}
        </div>
      </header>

      <main className="products-grid">
        {filteredProducts.length === 0 ? (
          <div className="no-products">
            <p>No products found matching your criteria.</p>
            <button onClick={resetFilters} className="reset-btn">
              Clear all filters
            </button>
          </div>
        ) : (
          filteredProducts.map(product => (
            <ProductCard
              key={product.id}
              product={product}
              onAddToCart={() => {/* Handle add to cart */}}
            />
          ))
        )}
      </main>
    </div>
  );
};

export default ProductListPage;
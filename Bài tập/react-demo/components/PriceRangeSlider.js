// PriceRangeSlider.js - Component slider lọc theo khoảng giá
import React, { useState, useEffect, useCallback } from 'react';
import './PriceRangeSlider.css';

const PriceRangeSlider = ({ 
  min = 0, 
  max = 1000, 
  selectedMin = 0, 
  selectedMax = 1000, 
  onChange,
  step = 1,
  currency = '$'
}) => {
  const [localMin, setLocalMin] = useState(selectedMin);
  const [localMax, setLocalMax] = useState(selectedMax);
  const [isDragging, setIsDragging] = useState(false);

  // Update local state when props change
  useEffect(() => {
    setLocalMin(selectedMin);
    setLocalMax(selectedMax);
  }, [selectedMin, selectedMax]);

  // Debounced onChange callback
  const debouncedOnChange = useCallback(
    debounce((newMin, newMax) => {
      onChange && onChange({ min: newMin, max: newMax });
    }, 300),
    [onChange]
  );

  const handleMinChange = (e) => {
    const value = Math.min(Number(e.target.value), localMax - step);
    setLocalMin(value);
    debouncedOnChange(value, localMax);
  };

  const handleMaxChange = (e) => {
    const value = Math.max(Number(e.target.value), localMin + step);
    setLocalMax(value);
    debouncedOnChange(localMin, value);
  };

  const handleMinInputChange = (e) => {
    const value = Math.min(Math.max(Number(e.target.value) || min, min), localMax - step);
    setLocalMin(value);
    onChange && onChange({ min: value, max: localMax });
  };

  const handleMaxInputChange = (e) => {
    const value = Math.max(Math.min(Number(e.target.value) || max, max), localMin + step);
    setLocalMax(value);
    onChange && onChange({ min: localMin, max: value });
  };

  // Calculate percentages for styling
  const minPercent = ((localMin - min) / (max - min)) * 100;
  const maxPercent = ((localMax - min) / (max - min)) * 100;

  return (
    <div className="price-range-slider">
      <div className="price-range-header">
        <label className="price-range-label">Price Range</label>
        <div className="price-range-values">
          <span>{currency}{localMin.toLocaleString()}</span>
          <span> - </span>
          <span>{currency}{localMax.toLocaleString()}</span>
        </div>
      </div>

      <div className="price-range-inputs">
        <input
          type="number"
          className="price-input min-input"
          placeholder="Min"
          value={localMin}
          min={min}
          max={max}
          onChange={handleMinInputChange}
          aria-label={`Minimum price, current value ${currency}${localMin}`}
        />
        <span className="input-separator">to</span>
        <input
          type="number"
          className="price-input max-input"
          placeholder="Max"
          value={localMax}
          min={min}
          max={max}
          onChange={handleMaxInputChange}
          aria-label={`Maximum price, current value ${currency}${localMax}`}
        />
      </div>

      <div className="slider-container">
        <div 
          className="slider-track"
          role="presentation"
        >
          <div 
            className="slider-range"
            style={{
              left: `${minPercent}%`,
              width: `${maxPercent - minPercent}%`
            }}
          />
        </div>

        <input
          type="range"
          className="slider-input slider-min"
          min={min}
          max={max}
          step={step}
          value={localMin}
          onChange={handleMinChange}
          onMouseDown={() => setIsDragging(true)}
          onMouseUp={() => setIsDragging(false)}
          onTouchStart={() => setIsDragging(true)}
          onTouchEnd={() => setIsDragging(false)}
          aria-label={`Minimum price slider, range ${min} to ${max}`}
        />

        <input
          type="range"
          className="slider-input slider-max"
          min={min}
          max={max}
          step={step}
          value={localMax}
          onChange={handleMaxChange}
          onMouseDown={() => setIsDragging(true)}
          onMouseUp={() => setIsDragging(false)}
          onTouchStart={() => setIsDragging(true)}
          onTouchEnd={() => setIsDragging(false)}
          aria-label={`Maximum price slider, range ${min} to ${max}`}
        />

        {/* Slider thumbs with tooltips */}
        <div 
          className={`slider-thumb slider-thumb-min ${isDragging ? 'dragging' : ''}`}
          style={{ left: `${minPercent}%` }}
        >
          <div className="slider-tooltip">
            {currency}{localMin.toLocaleString()}
          </div>
        </div>

        <div 
          className={`slider-thumb slider-thumb-max ${isDragging ? 'dragging' : ''}`}
          style={{ left: `${maxPercent}%` }}
        >
          <div className="slider-tooltip">
            {currency}{localMax.toLocaleString()}
          </div>
        </div>
      </div>

      <div className="slider-labels">
        <span className="slider-label-min">{currency}{min.toLocaleString()}</span>
        <span className="slider-label-max">{currency}{max.toLocaleString()}</span>
      </div>
    </div>
  );
};

// Utility function for debouncing
function debounce(func, wait) {
  let timeout;
  return function executedFunction(...args) {
    const later = () => {
      clearTimeout(timeout);
      func(...args);
    };
    clearTimeout(timeout);
    timeout = setTimeout(later, wait);
  };
}

export default PriceRangeSlider;
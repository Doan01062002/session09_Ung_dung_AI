# Version 2: Code đã được tối ưu hóa
import pandas as pd
from typing import Dict, Optional, Union
import os

def analyze_sales(file_path: str) -> Optional[Dict[str, Union[float, str, Dict[str, float]]]]:
    """
    Phân tích dữ liệu bán hàng từ file CSV một cách hiệu quả.
    
    Args:
        file_path (str): Đường dẫn đến file CSV chứa dữ liệu bán hàng
        
    Returns:
        Optional[Dict]: Dictionary chứa kết quả phân tích hoặc None nếu có lỗi
            - total_revenue (float): Tổng doanh thu
            - best_selling_product (str): Sản phẩm bán chạy nhất
            - monthly_revenue (Dict[str, float]): Doanh thu theo tháng
    """
    try:
        # Kiểm tra file tồn tại
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File {file_path} không tồn tại")
        
        # Đọc file với pandas - tối ưu cho file lớn
        # Sử dụng chunksize nếu file quá lớn
        file_size = os.path.getsize(file_path)
        
        if file_size > 100 * 1024 * 1024:  # > 100MB
            # Xử lý file lớn bằng chunks
            chunk_size = 10000
            total_revenue = 0
            product_quantities = {}
            monthly_revenue = {}
            
            for chunk in pd.read_csv(file_path, chunksize=chunk_size):
                chunk_result = _process_chunk(chunk)
                total_revenue += chunk_result['total_revenue']
                
                # Merge product quantities
                for product, qty in chunk_result['product_quantities'].items():
                    product_quantities[product] = product_quantities.get(product, 0) + qty
                
                # Merge monthly revenue
                for month, revenue in chunk_result['monthly_revenue'].items():
                    monthly_revenue[month] = monthly_revenue.get(month, 0) + revenue
        else:
            # Xử lý file nhỏ/trung bình
            df = pd.read_csv(file_path)
            result = _process_dataframe(df)
            return result
        
        # Tìm sản phẩm bán chạy nhất từ kết quả chunks
        best_selling_product = max(product_quantities, key=product_quantities.get)
        
        return {
            'total_revenue': total_revenue,
            'best_selling_product': best_selling_product,
            'monthly_revenue': monthly_revenue
        }
        
    except FileNotFoundError as e:
        print(f"Lỗi file: {e}")
        return None
    except pd.errors.EmptyDataError:
        print("File CSV trống hoặc không hợp lệ")
        return None
    except KeyError as e:
        print(f"Thiếu cột bắt buộc trong CSV: {e}")
        return None
    except Exception as e:
        print(f"Lỗi không mong muốn: {e}")
        return None

def _process_dataframe(df: pd.DataFrame) -> Dict[str, Union[float, str, Dict[str, float]]]:
    """Xử lý DataFrame và trả về kết quả phân tích."""
    # Validate required columns
    required_columns = ['OrderID', 'Product', 'Quantity', 'Price', 'Date']
    missing_columns = [col for col in required_columns if col not in df.columns]
    if missing_columns:
        raise KeyError(f"Thiếu cột: {missing_columns}")
    
    # Validate data types và clean data
    df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')
    df['Price'] = pd.to_numeric(df['Price'], errors='coerce')
    
    # Remove rows with invalid data
    df = df.dropna(subset=['Quantity', 'Price', 'Date'])
    
    if df.empty:
        raise ValueError("Không có dữ liệu hợp lệ sau khi cleaning")
    
    # Tính toán hiệu quả với pandas operations
    df['Revenue'] = df['Quantity'] * df['Price']
    df['Date'] = pd.to_datetime(df['Date'])
    df['YearMonth'] = df['Date'].dt.to_period('M').astype(str)
    
    # Tổng doanh thu
    total_revenue = df['Revenue'].sum()
    
    # Sản phẩm bán chạy nhất (theo số lượng)
    product_quantities = df.groupby('Product')['Quantity'].sum()
    best_selling_product = product_quantities.idxmax()
    
    # Doanh thu theo tháng
    monthly_revenue = df.groupby('YearMonth')['Revenue'].sum().to_dict()
    
    return {
        'total_revenue': float(total_revenue),
        'best_selling_product': best_selling_product,
        'monthly_revenue': monthly_revenue
    }

def _process_chunk(chunk: pd.DataFrame) -> Dict:
    """Xử lý một chunk của dữ liệu."""
    chunk['Revenue'] = pd.to_numeric(chunk['Quantity'], errors='coerce') * pd.to_numeric(chunk['Price'], errors='coerce')
    chunk['Date'] = pd.to_datetime(chunk['Date'], errors='coerce')
    chunk = chunk.dropna(subset=['Revenue', 'Date'])
    
    chunk['YearMonth'] = chunk['Date'].dt.to_period('M').astype(str)
    
    return {
        'total_revenue': chunk['Revenue'].sum(),
        'product_quantities': chunk.groupby('Product')['Quantity'].sum().to_dict(),
        'monthly_revenue': chunk.groupby('YearMonth')['Revenue'].sum().to_dict()
    }

# Test với cả hai version
if __name__ == "__main__":
    import time
    
    # Test optimized version
    start_time = time.time()
    result = analyze_sales('sales_data.csv')
    end_time = time.time()
    
    if result:
        print("=== PHIÊN BẢN TỐI ƯU ===")
        print(f"Thời gian xử lý: {end_time - start_time:.4f}s")
        print(f"Tổng doanh thu: {result['total_revenue']:,.0f} VND")
        print(f"Sản phẩm bán chạy nhất: {result['best_selling_product']}")
        print(f"Doanh thu theo tháng: {result['monthly_revenue']}")
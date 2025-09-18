# Version 1: Code ban đầu do AI tạo ra
import csv
from datetime import datetime
from collections import defaultdict

def analyze_sales(file_path):
    try:
        total_revenue = 0
        product_quantities = defaultdict(int)
        monthly_revenue = defaultdict(float)
        
        with open(file_path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Tính doanh thu cho từng dòng
                revenue = int(row['Quantity']) * float(row['Price'])
                total_revenue += revenue
                
                # Đếm số lượng sản phẩm
                product_quantities[row['Product']] += int(row['Quantity'])
                
                # Tính doanh thu theo tháng
                date_obj = datetime.strptime(row['Date'], '%Y-%m-%d')
                month_key = f"{date_obj.year}-{date_obj.month:02d}"
                monthly_revenue[month_key] += revenue
        
        # Tìm sản phẩm bán chạy nhất
        best_selling_product = max(product_quantities, key=product_quantities.get)
        
        return {
            'total_revenue': total_revenue,
            'best_selling_product': best_selling_product,
            'monthly_revenue': dict(monthly_revenue)
        }
        
    except FileNotFoundError:
        print(f"File {file_path} không tồn tại")
        return None
    except Exception as e:
        print(f"Lỗi xử lý file: {e}")
        return None

# Test function
if __name__ == "__main__":
    result = analyze_sales('sales_data.csv')
    if result:
        print(f"Tổng doanh thu: {result['total_revenue']:,.0f} VND")
        print(f"Sản phẩm bán chạy nhất: {result['best_selling_product']}")
        print(f"Doanh thu theo tháng: {result['monthly_revenue']}")
import sys
import io

def main():
    # Use TextIOWrapper safely for any potential encoding issues
    try:
        input_stream = io.TextIOWrapper(sys.stdin.buffer, encoding='utf-8', errors='ignore')
    except Exception:
        input_stream = sys.stdin

    current_country = None
    current_sales = 0.0

    for line in input_stream:
        try:
            line = line.strip()
            if not line:
                continue
                
            parts = line.split('\t')
            if len(parts) != 2:
                continue
                
            country = parts[0].strip()
            sales_str = parts[1].strip()
            
            try:
                sales = float(sales_str)
            except ValueError:
                continue
                
            if current_country == country:
                current_sales += sales
            else:
                if current_country is not None:
                    print("{0}\t{1:.2f}".format(current_country, current_sales))
                    
                current_country = country
                current_sales = sales
                
        except Exception:
            # Trap line-level errors to prevent full crash
            pass
            
    if current_country is not None:
        try:
            print("{0}\t{1:.2f}".format(current_country, current_sales))
        except Exception:
            pass

if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass

import sys
import csv
import io

def main():
    # Use TextIOWrapper with errors='ignore' to prevent catastrophic UnicodeDecodeError 
    # crashes if the dataset contains strange international characters
    try:
        input_stream = io.TextIOWrapper(sys.stdin.buffer, encoding='utf-8', errors='ignore')
    except Exception:
        input_stream = sys.stdin

    # Safely handle CSV commas inside descriptions
    reader = csv.reader(input_stream)
    
    # Safely skip the header row
    try:
        header = next(reader)
    except Exception:
        pass
        
    for row in reader:
        try:
            # Ensure the row has the exact number of required columns
            if len(row) < 8:
                continue
                
            quantity_str = row[3].strip()
            unit_price_str = row[5].strip()
            country = row[7].strip()
            
            # Skip invalid lines
            if not country or not quantity_str or not unit_price_str:
                continue
                
            quantity = float(quantity_str)
            unit_price = float(unit_price_str)
            
            # Ignore rows with negative or zero values (cancellations/returns/errors)
            if quantity <= 0 or unit_price <= 0:
                continue
                
            sales = quantity * unit_price
            
            # Format using standard python string formatting (compatible with older Python 3)
            print("{0}\t{1}".format(country, sales))
            
        except Exception:
            # General catch-all locally wrapping the loop ensures ONE bad row
            # never crashes the entire Hadoop data stream
            pass

if __name__ == "__main__":
    try:
        main()
    except Exception:
        # Failsafe: ensures mapper returns clean exit code 0 under extreme failure cases
        pass

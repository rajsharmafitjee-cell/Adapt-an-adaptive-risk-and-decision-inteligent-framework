import pandas as pd
import numpy as np
import os

# Set random seed for reproducibility
np.random.seed(42)
N_ROWS = 1000 # 1000 rows per dataset

def generate_manufacturing():
    machine_id = [f"M{np.random.randint(1, 50)}" for _ in range(N_ROWS)]
    temperature = np.random.normal(75, 10, N_ROWS)
    vibration = np.random.normal(3.0, 1.5, N_ROWS)
    pressure = np.random.normal(105, 8, N_ROWS)
    runtime_hours = np.random.randint(100, 5000, N_ROWS)
    
    # Logic: Higher temp, vibration, pressure, and runtime increase failure chance
    risk_score = (temperature > 85).astype(int) + (vibration > 4.5).astype(int) + \
                 (pressure > 115).astype(int) + (runtime_hours > 3500).astype(int)
    
    # Add some noise so it's not 100% predictable
    noise = np.random.choice([0, 1, -1], N_ROWS, p=[0.8, 0.1, 0.1])
    failure = np.where((risk_score + noise) >= 3, 1, 0)
    
    df = pd.DataFrame({
        "machine_id": machine_id, "temperature": np.round(temperature, 1),
        "vibration": np.round(vibration, 1), "pressure": np.round(pressure, 1),
        "runtime_hours": runtime_hours, "failure": failure
    })
    df.to_csv("sample_manufacturing.csv", index=False)

def generate_ecommerce():
    product_id = [f"P{np.random.randint(1, 200)}" for _ in range(N_ROWS)]
    units_sold = np.random.randint(10, 300, N_ROWS)
    price = np.random.choice([199, 299, 499, 799, 999, 1299], N_ROWS)
    stock_level = np.random.randint(0, 150, N_ROWS)
    reorder_point = np.random.randint(20, 60, N_ROWS)
    
    # Logic: Stockout happens if stock is below reorder point and units sold are high
    risk_score = (stock_level < reorder_point).astype(int) + (units_sold > 150).astype(int)
    noise = np.random.choice([0, 1], N_ROWS, p=[0.9, 0.1])
    stockout = np.where((risk_score + noise) >= 2, 1, 0)
    
    df = pd.DataFrame({
        "product_id": product_id, "units_sold": units_sold,
        "price": price, "stock_level": stock_level,
        "reorder_point": reorder_point, "stockout": stockout
    })
    df.to_csv("sample_ecommerce.csv", index=False)

def generate_it_infrastructure():
    server_id = [f"SRV{np.random.randint(1, 100)}" for _ in range(N_ROWS)]
    cpu_usage = np.random.randint(10, 100, N_ROWS)
    memory_usage = np.random.randint(20, 100, N_ROWS)
    disk_io = np.random.randint(50, 500, N_ROWS)
    network_traffic = np.random.randint(100, 2000, N_ROWS)
    
    # Logic: Crash risk if CPU > 85, Memory > 85, Disk > 400, Network > 1500
    risk_score = (cpu_usage > 85).astype(int) + (memory_usage > 85).astype(int) + \
                 (disk_io > 400).astype(int) + (network_traffic > 1500).astype(int)
    noise = np.random.choice([0, 1], N_ROWS, p=[0.85, 0.15])
    server_crash = np.where((risk_score + noise) >= 3, 1, 0)
    
    df = pd.DataFrame({
        "server_id": server_id, "cpu_usage": cpu_usage,
        "memory_usage": memory_usage, "disk_io": disk_io,
        "network_traffic": network_traffic, "server_crash": server_crash
    })
    df.to_csv("sample_it_infrastructure.csv", index=False)

def generate_healthcare():
    patient_id = [f"PT{np.random.randint(1, 500)}" for _ in range(N_ROWS)]
    age = np.random.randint(18, 95, N_ROWS)
    length_of_stay = np.random.randint(1, 20, N_ROWS)
    num_medications = np.random.randint(1, 25, N_ROWS)
    comorbidity_score = np.random.randint(0, 8, N_ROWS)
    
    # Logic: Readmission risk if age > 70, stay > 10 days, meds > 15, comorbidity > 4
    risk_score = (age > 70).astype(int) + (length_of_stay > 10).astype(int) + \
                 (num_medications > 15).astype(int) + (comorbidity_score > 4).astype(int)
    noise = np.random.choice([0, 1], N_ROWS, p=[0.85, 0.15])
    readmission = np.where((risk_score + noise) >= 3, 1, 0)
    
    df = pd.DataFrame({
        "patient_id": patient_id, "age": age,
        "length_of_stay": length_of_stay, "num_medications": num_medications,
        "comorbidity_score": comorbidity_score, "readmission": readmission
    })
    df.to_csv("sample_healthcare.csv", index=False)

if __name__ == "__main__":
    # Change directory to where the script is
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    print("Generating 1,000 rows for Manufacturing...")
    generate_manufacturing()
    
    print("Generating 1,000 rows for E-commerce...")
    generate_ecommerce()
    
    print("Generating 1,000 rows for IT Infrastructure...")
    generate_it_infrastructure()
    
    print("Generating 1,000 rows for Healthcare...")
    generate_healthcare()
    
    print("All datasets generated successfully! Total 4,000 rows ready.")
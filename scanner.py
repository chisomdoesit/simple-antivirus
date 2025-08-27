import os
import hashlib
from datetime import datetime

def load_malicious_hashes(file_path):
    with open(file_path, 'r') as f:
        return set(line.strip() for line in f.readlines())

def hash_file(filepath):
    sha256 = hashlib.sha256()
    try:
        with open(filepath, 'rb') as f:
            while chunk := f.read(8192):
                sha256.update(chunk)
        return sha256.hexdigest()
    except Exception as e:
        print(f"Failed to hash {filepath}: {e}")
        return None

def log_message(logfile, message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(logfile, 'a') as f:
        f.write(f"{timestamp} - {message}\n")

def scan_directory(directory, malicious_hashes, logfile="scan_results.txt"):
    print(f"Scanning directory: {directory}\n")
    log_message(logfile, f"Started scanning directory: {directory}")

    for root, dirs, files in os.walk(directory):
        for file in files:
            full_path = os.path.join(root, file)
            file_hash = hash_file(full_path)
            if file_hash:
                if file_hash in malicious_hashes:
                    alert_msg = f"[ALERT] Malicious file found: {full_path}"
                    print(alert_msg)
                    log_message(logfile, alert_msg)
                else:
                    clean_msg = f"Scanned: {full_path} [Clean]"
                    print(clean_msg)
                    log_message(logfile, clean_msg)

    log_message(logfile, f"Finished scanning directory: {directory}\n")

if __name__ == "__main__":
    malicious_hashes = load_malicious_hashes("malicious_hashes.txt")
    target_dir = input("Enter directory to scan: ")
    scan_directory(target_dir, malicious_hashes)

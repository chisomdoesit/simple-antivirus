\# Simple Antivirus Scanner



A beginner-friendly Python project that scans files in a directory, calculates their SHA-256 hashes, and compares them against a list of known malicious hashes.



\## Features

* SHA-256 file hashing
* Detection of malicious files via hash comparison
* Logging of all scan results with timestamps
* Scans entire directories recursively



\## Usage

1. Clone the repo:


"git clone https://github.com/chisomdoesit/simple-antivirus.git"



"cd simple-antivirus"



2\. Edit malicious\_hashes.txt and add SHA-256 hashes of files you want flagged.



To hash files in Powershell:

"Get-FileHash .\\empty.txt -Algorithm SHA256"



Then add that file hash to malicious\_hashes.txt



3\. Run the scanner:



"python scanner.py"



When prompted "Enter directory to scan:"



type "." to scan the current directory



Now view results.







Future Improvements 

* Quarantine malicious files into a secure folder
* Pull real threat hashes from online databases (e.g., VirusTotal API) 
* Add a simple GUI with Tkinter for non-technical users

# 


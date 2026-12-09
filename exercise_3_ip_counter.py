# exercise_3_ip_counter.py
# Description: Reads a log file of IP addresses and counts how many times each appears.

def count_ips(filename):
    # Create an empty dictionary to store our counts.
    # It will look like this later: {'192.168.1.1': 5, '10.0.0.2': 3}
    ip_counts = {}

    try:
        # Open the file in read mode ('r')
        with open(filename, 'r') as file:
            # Loop through the file line by line
            for line in file:
                # Clean up the line (remove spaces and newline characters)
                ip = line.strip()
                
                # Skip empty lines
                if not ip:
                    continue
                
                # The Counting Logic (Hash Map Magic)
                # If the IP is already in our dictionary, add 1 to its count.
                # If it's not, add it to the dictionary with a starting count of 1.
                if ip in ip_counts:
                    ip_counts[ip] += 1
                else:
                    ip_counts[ip] = 1
                    
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        return

    # Print the results
    print(f"--- IP Address Counts for {filename} ---")
    # We use .items() to loop through both the key (ip) and value (count)
    for ip, count in ip_counts.items():
        print(f"{ip}: {count} times")

if __name__ == "__main__":
    # We pass the name of the file we created in the previous step
    count_ips("access.log")

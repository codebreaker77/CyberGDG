import os

def solve():
	file_path = './apple_pie'
	if not os.path.exists(file_path):
    	print("Error: apple_pie not found in this folder.")
return

	# Use the key discovered in your friend's XOR brute-force
	# Based on 'gdg{', if 'b' (0x62) ^ key = 'g' (0x67), the key is likely 5
	key = 5
    
	with open(file_path, 'rb') as f:
    	binary_data = f.read()

	print(f"--- Scanning binary with XOR Key: {key} ---")
    
	# We decode the entire binary file with the key
	decoded_data = bytearray()
	for byte in binary_data:
    	decoded_data.append(byte ^ key)
    
	# Convert to string, ignoring errors for non-ASCII bytes
	decoded_string = decoded_data.decode('ascii', errors='ignore')
    
	# Search for the flag pattern
	if "gdg{" in decoded_string:
    	start_index = decoded_string.find("gdg{")
    	# Flags are usually 20-40 characters; let's grab a healthy chunk
    	flag = decoded_string[start_index:start_index+50].split('}')[0] + "}"
print(f"SUCCESS! Found Flag: {flag}")
	else:
    	print("Flag not found with this key. Trying to brute-force all keys...")
    	for k in range(1, 256):
        	test_decoded = "".join(chr(b ^ k) for b in binary_data if 32 <= (b ^ k) <= 126)
        	if "gdg{" in test_decoded:
            	start = test_decoded.find("gdg{")
            	found_flag = test_decoded[start:start+50].split('}')[0] + "}"
            	print(f"FOUND with Key {k}: {found_flag}")
            	break

if __name__ == "__main__":
	solve()

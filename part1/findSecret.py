import dpkt
import socket

def analyze_pcap(filename):
    
    with open(filename, 'rb') as f:
        pcap = dpkt.pcap.Reader(f)
        
        for ts, buf in pcap:
            try:
                eth = dpkt.ethernet.Ethernet(buf)
                ip = eth.data   
                tcp = ip.data

                data = tcp.data.decode('utf-8', errors='ignore')
                lines = data.split('\r\n')
                request_line = lines[0]
                
                # Check URL for secret parameters
                if '?secret=' in request_line:
                    secret_value = request_line.split('?secret=')[1].split()[0]
                    print(f"Secret found in URL parameter:")
                    print(f"  Key: secret")
                    print(f"  Value: {secret_value}")
                    print()
                
                for line in lines[1:]:
                    if ':' in line:
                        key, value = line.split(':', 1)
                        key = key.strip()
                        value = value.strip()
                    
                        # Look for secret-related headers
                        if any(word in key.lower() for word in ['secret', 'password', 'token', 'api', 'auth']):
                            print(f"Secret found in HTTP header:")
                            print(f"  Key: {key}")
                            print(f"  Value: {value}")
                            print()
            
            except:
                continue

if __name__ == "__main__":
    filename = "PCAP1_1.pcap"
    analyze_pcap(filename)
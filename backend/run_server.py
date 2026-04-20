import subprocess
import time
import sys

print("=" * 60)
print("Starting Paperclip CrewAI Server...")
print("=" * 60)

# Start server
server_process = subprocess.Popen(
    [sys.executable, "main.py"],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

print("\nWaiting for server to start...")
time.sleep(3)

# Check if server is running
if server_process.poll() is None:
    print("✓ Server started successfully!")
    print("\nServer is running at: http://localhost:3100")
    print("API Docs: http://localhost:3100/docs")
    print("\nPress Ctrl+C to stop the server")
    
    try:
        # Keep running and show output
        while True:
            output = server_process.stdout.readline()
            if output:
                print(output.strip())
            time.sleep(0.1)
    except KeyboardInterrupt:
        print("\n\nStopping server...")
        server_process.terminate()
        server_process.wait()
        print("Server stopped.")
else:
    print("✗ Server failed to start!")
    stdout, stderr = server_process.communicate()
    print("\nError output:")
    print(stderr)

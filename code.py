import paramiko
import os

def copy_file_to_servers(local_file, remote_path, servers, username, password=None, key_file=None):
    """
    Copy a file to multiple servers via SSH.
    
    Args:
        local_file: Path to local file to copy
        remote_path: Destination path on remote servers
        servers: List of server IPs/hostnames
        username: SSH username
        password: SSH password (or None if using key_file)
        key_file: Path to SSH private key file
    """
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    
    for server in servers:
        try:
            print(f"Connecting to {server}...")
            if key_file:
                ssh.connect(server, username=username, key_filename=key_file)
            else:
                ssh.connect(server, username=username, password=password)
            
            sftp = ssh.open_sftp()
            print(f"Copying {local_file} to {server}:{remote_path}")
            sftp.put(local_file, remote_path)
            sftp.close()
            print(f"Successfully copied to {server}")
        except Exception as e:
            print(f"Error copying to {server}: {e}")
        finally:
            ssh.close()

if __name__ == "__main__":
    local_file = "/path/to/local/file.txt"
    remote_path = "/path/to/remote/file.txt"
    servers = ["192.168.1.100", "192.168.1.101", "192.168.1.102"]
    username = "ubuntu"
    key_file = "/path/to/private/key"
    
    copy_file_to_servers(local_file, remote_path, servers, username, key_file=key_file)
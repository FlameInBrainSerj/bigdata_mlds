import threading

import paramiko

strdata = ""
fulldata = ""


class ssh:
    shell = None
    client = None
    transport = None

    def __init__(self, address, username, ssh_key_file):
        print("Connecting to server on ip", str(address) + ".")
        self.client = paramiko.client.SSHClient()
        self.client.set_missing_host_key_policy(paramiko.client.AutoAddPolicy())
        self.client.connect(
            address,
            username=username,
            key_filename=ssh_key_file,
        )
        self.transport = paramiko.Transport((address, 22))
        self.transport.connect(username=username, key_filename=ssh_key_file)

        thread = threading.Thread(target=self.process)
        thread.daemon = True
        thread.start()

    def close_connection(self):
        if self.client is not None:
            self.client.close()
            self.transport.close()

    def open_shell(self):
        self.shell = self.client.invoke_shell()

    def send_shell(self, command):
        if self.shell:
            self.shell.send(command + "\n")
        else:
            print("Shell not opened.")

    def process(self):
        global strdata, fulldata
        while True:
            # Print data when available
            if self.shell is not None and self.shell.recv_ready():
                alldata = self.shell.recv(1024)
                while self.shell.recv_ready():
                    alldata += self.shell.recv(1024)
                strdata = strdata + str(alldata)
                fulldata = fulldata + str(alldata)
                strdata = self.print_lines(
                    strdata
                )  # print all received data except last line

    def print_lines(self, data):
        last_line = data
        if "\n" in data:
            lines = data.splitlines()
            for i in range(0, len(lines) - 1):
                print(lines[i])
            last_line = lines[len(lines) - 1]
            if data.endswith("\n"):
                print(last_line)
                last_line = ""
        return last_line

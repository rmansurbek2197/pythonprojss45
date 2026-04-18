import time
import os

class FileWatcher:
    def __init__(self, directory):
        self.directory = directory
        self.last_modification_time = {}

    def watch(self):
        while True:
            for filename in os.listdir(self.directory):
                filepath = os.path.join(self.directory, filename)
                if os.path.isfile(filepath):
                    modification_time = os.path.getmtime(filepath)
                    if filename not in self.last_modification_time or modification_time > self.last_modification_time[filename]:
                        print(f"File {filename} has been modified")
                        self.last_modification_time[filename] = modification_time
            time.sleep(1)

file_watcher = FileWatcher('/path/to/directory')
file_watcher.watch()
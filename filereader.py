class FileReaderIterator: 
    def __init__(self, filename, chunk_size=3): 
        self.file = open(filename, "r") 

 

        self.chunk_size = chunk_size 
        self.lines = [] 
    def __iter__(self): 
        return self 
    def __next__(self): 
        self.lines = [self.file.readline().strip() for _ in range(self.chunk_size)] 
        if not any(self.lines):  
            self.file.close() 
            raise StopIteration 
        return self.lines 
with open("sample.txt", "w") as file: 
    file.write("Line 1\nLine 2\nLine 3\nLine 4\nLine 5\nLine 6\nLine 7\nLine 8\n") 
reader = FileReaderIterator("sample.txt", chunk_size=2) 
print(next(reader))  
print(next(reader))  
print(next(reader)) 
print(next(reader))  
class BatchDataIterator:
    def __init__(self, data_source, batch_size):
        self.data_source = data_source     
        self.batch_size = batch_size
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        """Return the next batch of data."""
        if self.index >= len(self.data_source):
            raise StopIteration

        start = self.index
        end = start + self.batch_size

        batch = self.data_source[start:end]   
        self.index = end                     

        return batch




student_records = [f"Student-{i}" for i in range(1, 26)]  

processor = BatchDataIterator(student_records, 5)

for batch in processor:
    print("Batch:", batch)

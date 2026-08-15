class TextChunker:
    def __init__(
        self,
        *,
        max_chars: int = 500,
        overlap: int = 100,
    ):

        if max_chars <= 0:
            raise ValueError("max_chars must be greater than 0")

        if overlap < 0:
            raise ValueError("overlap must be greater than or equal to 0")

        if overlap >= max_chars:
            raise ValueError("overlap must be smaller than max chars")

        self.max_chars = max_chars
        self.overlap = overlap

    def chunk(self, text: str) -> list[str]:
        if not text.strip():
            return []

        paragraphs = text.split("\n\n")
        chunks = []

        for paragraph in paragraphs:
            paragraph = paragraph.strip()

            if not paragraph:
                continue

            paragraph_chunks = self._split_long_paragraph(paragraph)
            chunks.extend(paragraph_chunks)

        return chunks

    def _split_long_paragraph(self, paragraph: str) -> list[str]:
        if len(paragraph) <= self.max_chars:
            return [paragraph]

        chunks = []
        step = self.max_chars - self.overlap
        start = 0

        while start < len(paragraph):
            end = start + self.max_chars
            chunks.append(paragraph[start:end])
            start += step

        return chunks

text = """
Company Leave Policy

Employees receive 10 days of annual leave each year.

Remote Work Policy
"""

chunker = TextChunker(
    max_chars=20,
    overlap=5,
)

result = chunker.chunk(text)

for index, chunk in enumerate(result, start=1):
    print(f"Chunk {index}: {chunk}")



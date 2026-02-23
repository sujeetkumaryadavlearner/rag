"""Document parsing helpers (placeholder)."""


def parse_document(file_bytes: bytes) -> str:
    return file_bytes.decode(errors='ignore') if isinstance(file_bytes, (bytes, bytearray)) else str(file_bytes)

import json
import threading
from typing import List, Optional


def sse_frame(event: Optional[str], payload) -> bytes:
    """One SSE frame. ``payload`` is JSON-encoded unless it is already a string."""
    data = payload if isinstance(payload, str) else json.dumps(payload, ensure_ascii=False)
    name = f"event: {event}\n" if event else ""
    return f"{name}data: {data}\n\n".encode("utf-8")


class SseServer:
    """A fixture-server handler that serves one scripted SSE response per request.

    Can split frames into small pieces, so the client sees frame, JSON and multi-byte
    character boundaries in arbitrary places.

    :param pause_after_first: when set, the server holds back every frame after the
        first until this event is set, to prove the client is not buffering.
    :param chunked: use chunked transfer encoding. When False the body has no declared
        length and ends when the connection closes, as behind some proxies.
    """

    def __init__(
        self,
        frames: List[bytes],
        pause_after_first: Optional[threading.Event] = None,
        chunk_size: int = 0,
        chunked: bool = True,
    ):
        self.frames = frames
        self.pause_after_first = pause_after_first
        self.chunk_size = chunk_size
        self.chunked = chunked
        self.requests: List[dict] = []

    def __call__(self, h) -> None:
        length = int(h.headers.get("Content-Length", 0))
        self.requests.append(
            {"method": h.command, "path": h.path, "headers": dict(h.headers), "body": json.loads(h.rfile.read(length))}
        )
        h.protocol_version = "HTTP/1.1"
        h.send_response(200)
        h.send_header("Content-Type", "text/event-stream")
        if self.chunked:
            h.send_header("Transfer-Encoding", "chunked")
        else:
            h.send_header("Connection", "close")
        h.end_headers()
        for i, frame in enumerate(self.frames):
            step = self.chunk_size or len(frame)
            for start in range(0, len(frame), step):
                piece = frame[start : start + step]
                h.wfile.write(f"{len(piece):x}\r\n".encode() + piece + b"\r\n" if self.chunked else piece)
                h.wfile.flush()
            if i == 0 and self.pause_after_first is not None:
                self.pause_after_first.wait(10)
        if self.chunked:
            h.wfile.write(b"0\r\n\r\n")
            h.wfile.flush()
        h.close_connection = True

import io
import math

import cv2
import numpy
from PIL import Image


class errors:
    class UnsupportedAnimation(Exception):
        pass

def encode(data: bytes, format: str) -> bytes:
    img = Image.open(io.BytesIO(data)).convert("RGB")
    
    if getattr(img, "n_frames", 1) > 1 or getattr(img, "is_animated", False):
        raise errors.UnsupportedAnimation()
    
    out = io.BytesIO()
    img.save(
        out,
        format.upper(),
        compress_level=9,
        #optimize=True
    )
    return out.getvalue()

def format(x: bytes) -> str:
    "lower string"
    
    format = Image.open(io.BytesIO(x)).format
    
    if format is None:
        raise ValueError("Unknown image format")
    
    return format.lower()

def resize(data: bytes, resolution: int, format: str) -> bytes:
    img = cv2.imdecode(
        numpy.frombuffer(data, numpy.uint8),
        cv2.IMREAD_UNCHANGED
    )
    
    if img is None:
        raise ValueError("Failed to decode image")
    
    height, width = img.shape[:2]
    
    scale = resolution / math.sqrt(width * height)
    
    if scale < 1.0:
        new_width = math.floor(width * scale)  # round
        new_height = math.floor(height * scale)# round
        
        img = cv2.resize(
            img,
            (new_width, new_height),
            interpolation=cv2.INTER_AREA
        )
    
    success, encoded = cv2.imencode(
        f".{format.lower()}",
        img
    )
    
    if not success:
        raise ValueError("Failed to encode image")
    
    return encoded.tobytes()
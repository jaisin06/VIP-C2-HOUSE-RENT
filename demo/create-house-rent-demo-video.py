from io import BytesIO
import math
import os
import struct

from PIL import Image, ImageDraw, ImageFont


ROOT = os.path.dirname(__file__)
OUTPUT = os.path.join(ROOT, "HOUSE_RENT_demo_video.avi")
WIDTH, HEIGHT = 1280, 720
FPS = 12


SLIDES = [
    {
        "duration": 5.2,
        "label": "Project Title",
        "title": "HOUSE RENT",
        "subtitle": "MERN rental application demo",
        "bullets": [
            "Search rental properties",
            "Register as tenant or owner",
            "Owner approval and property management",
            "Booking requests with admin oversight",
        ],
    },
    {
        "duration": 6.2,
        "label": "Program",
        "title": "Program Overview",
        "subtitle": "React frontend + Express backend + MongoDB",
        "code_title": "Project structure",
        "code": [
            "client/  React + Vite user interface",
            "server/  Express REST API",
            "routes/  auth, property, booking, admin",
            "models/  User, Property, Booking",
            "controllers/  application logic",
        ],
    },
    {
        "duration": 7.2,
        "label": "How to Run",
        "title": "How to Run the Project",
        "subtitle": "Start MongoDB, backend, and frontend",
        "code_title": "Terminal commands",
        "code": [
            "cd server",
            "npm install",
            "npm run dev",
            "",
            "cd ../client",
            "npm install",
            "npm run dev",
        ],
    },
    {
        "duration": 6.2,
        "label": "Output",
        "title": "Expected Output",
        "subtitle": "Two local services should be available",
        "terminal": [
            "Backend:  Server listening on http://localhost:8000",
            'API:      { "message": "HouseRent API is running" }',
            "Frontend: VITE ready at http://localhost:5173",
            "Browser:  HouseRent home page opens successfully",
        ],
    },
    {
        "duration": 7.2,
        "label": "App Screens",
        "title": "Main Application Screens",
        "subtitle": "The interface supports the complete rental flow",
        "cards": [
            ("Home", "Browse properties or create an account"),
            ("Register/Login", "Tenant and owner account access"),
            ("Properties", "Filter by location, rent, type, status"),
            ("Owner", "Add property and manage bookings"),
            ("Admin", "Approve owners and view listings"),
        ],
    },
    {
        "duration": 5.2,
        "label": "Final",
        "title": "HOUSE RENT",
        "subtitle": "Demo complete",
        "bullets": [
            "Backend REST API: http://localhost:8000",
            "Frontend app: http://localhost:5173",
            "Built with MongoDB, Express, React, Node.js",
        ],
    },
]


def font(size, bold=False, mono=False):
    names = []
    if mono:
        names = ["consolab.ttf", "consola.ttf"]
    elif bold:
        names = ["arialbd.ttf", "segoeuib.ttf"]
    else:
        names = ["arial.ttf", "segoeui.ttf"]
    for name in names:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


FONTS = {
    "brand": font(30, True),
    "label": font(20, True),
    "title": font(76, True),
    "title_small": font(52, True),
    "subtitle": font(30, True),
    "bullet": font(28, False),
    "code_title": font(24, True),
    "code": font(25, False, True),
    "card_title": font(28, True),
    "card_text": font(18, False),
}


def lerp(a, b, t):
    return int(a + (b - a) * t)


def ease(t):
    t = max(0, min(1, t))
    if t < 0.5:
        return 2 * t * t
    return 1 - ((-2 * t + 2) ** 2) / 2


def rounded(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def text(draw, xy, value, fill, fnt, anchor=None):
    draw.text(xy, value, fill=fill, font=fnt, anchor=anchor)


def background(draw, progress):
    for y in range(HEIGHT):
        t = y / HEIGHT
        r = lerp(16, 245, t * 0.55)
        g = lerp(42, 158, t * 0.75)
        b = lerp(67, 11, t * 0.45)
        draw.line([(0, y), (WIDTH, y)], fill=(r, g, b))
    for i in range(9):
        x = int(((i * 173 + progress * 80) % (WIDTH + 160)) - 80)
        y = 95 + ((i * 67) % 510)
        draw.rounded_rectangle((x, y, x + 108, y + 78), radius=8, fill=(255, 255, 255, 35))
        draw.rectangle((x + 45, y - 26, x + 63, y), fill=(255, 255, 255, 35))


def header(draw, slide, local_progress):
    draw.rectangle((0, 0, WIDTH, 82), fill=(15, 23, 42))
    text(draw, (58, 22), "HOUSE RENT", (248, 250, 252), FONTS["brand"])
    text(draw, (WIDTH - 58, 28), slide["label"], (253, 230, 138), FONTS["label"], "ra")
    draw.rectangle((58, 64, WIDTH - 58, 68), fill=(84, 93, 110))
    draw.rectangle((58, 64, 58 + int((WIDTH - 116) * local_progress), 68), fill=(251, 191, 36))


def bullets(draw, items, x, y, progress):
    for idx, item in enumerate(items):
        appear = ease((progress - idx * 0.13) * 2.4)
        if appear < 0.05:
            continue
        yy = int(y + idx * 54 + (1 - appear) * 14)
        fill = (248, 250, 252, int(255 * appear))
        draw.ellipse((x, yy + 9, x + 16, yy + 25), fill=(251, 191, 36, int(255 * appear)))
        text(draw, (x + 28, yy), item, fill, FONTS["bullet"])


def code_box(draw, title, lines, x, y, w, h, progress):
    rounded(draw, (x, y, x + w, y + h), 8, (15, 23, 42))
    text(draw, (x + 26, y + 21), title, (253, 230, 138), FONTS["code_title"])
    draw.rectangle((x + 26, y + 62, x + w - 26, y + 63), fill=(81, 91, 112))
    for idx, line in enumerate(lines):
        appear = ease((progress - idx * 0.09) * 3.4)
        if appear < 0.05:
            continue
        base = (134, 239, 172) if line.startswith(("npm", "cd")) else (226, 232, 240)
        fill = (*base, int(255 * appear))
        text(draw, (x + 30, y + 90 + idx * 42), line or " ", fill, FONTS["code"])


def mock_window(draw, progress):
    x, y, w, h = 710, 174, 470, 358
    rounded(draw, (x, y, x + w, y + h), 8, (248, 250, 252))
    draw.rectangle((x, y, x + w, y + 48), fill=(15, 23, 42))
    text(draw, (x + 22, y + 13), "http://localhost:5173", (226, 232, 240), font(18))
    text(draw, (x + 28, y + 80), "HouseRent", (15, 23, 42), font(30, True))
    text(draw, (x + 28, y + 128), "Find Your Perfect Rental Property", (51, 65, 85), font(22, True))
    text(draw, (x + 28, y + 166), "Search properties, submit booking requests,", (71, 85, 105), font(18))
    text(draw, (x + 28, y + 194), "and manage rentals all in one place.", (71, 85, 105), font(18))
    rounded(draw, (x + 28, y + 244, x + 196, y + 288), 7, (37, 99, 235))
    text(draw, (x + 48, y + 256), "Browse Properties", (255, 255, 255), font(16, True))
    rounded(draw, (x + 216, y + 244, x + 346, y + 288), 7, (248, 250, 252), (37, 99, 235), 2)
    text(draw, (x + 248, y + 256), "Register", (37, 99, 235), font(16, True))
    pulse = 0.5 + math.sin(progress * math.pi * 8) * 0.5
    color = (245, 158 + int(40 * pulse), 11)
    draw.rounded_rectangle((x + 23, y + 239, x + 201, y + 293), radius=8, outline=color, width=5)


def cards(draw, cards_data, progress):
    for idx, (heading, desc) in enumerate(cards_data):
        col, row = idx % 3, idx // 3
        x = 82 + col * 374
        y = 268 + row * 150
        appear = ease((progress - idx * 0.1) * 3)
        yy = int(y + (1 - appear) * 20)
        rounded(draw, (x, yy, x + 328, yy + 112), 8, (248, 250, 252))
        text(draw, (x + 24, yy + 21), heading, (15, 23, 42), FONTS["card_title"])
        text(draw, (x + 24, yy + 62), desc, (51, 65, 85), FONTS["card_text"])


def locate_slide(seconds):
    cursor = 0
    for slide in SLIDES:
        if seconds < cursor + slide["duration"]:
            return slide, (seconds - cursor) / slide["duration"]
        cursor += slide["duration"]
    return SLIDES[-1], 1


def render(seconds, total):
    img = Image.new("RGB", (WIDTH, HEIGHT), (15, 23, 42))
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    slide, local = locate_slide(seconds)
    background(draw, seconds / total)
    header(draw, slide, local)

    enter = ease(local * 2.2)
    title_y = int(132 + (1 - enter) * 24)
    title_font = FONTS["title_small"] if len(slide["title"]) > 16 else FONTS["title"]
    text(draw, (78, title_y), slide["title"], (255, 255, 255, int(255 * enter)), title_font)
    text(draw, (82, title_y + 100), slide["subtitle"], (253, 230, 138, int(255 * enter)), FONTS["subtitle"])

    if "bullets" in slide:
        bullets(draw, slide["bullets"], 106, 320, local)
        if slide["title"] == "HOUSE RENT":
            mock_window(draw, local)
    if "code" in slide:
        code_box(draw, slide["code_title"], slide["code"], 86, 300, 1090, 326, local)
    if "terminal" in slide:
        code_box(draw, "Expected terminal and browser output", slide["terminal"], 86, 292, 1090, 292, local)
        mock_window(draw, local)
    if "cards" in slide:
        cards(draw, slide["cards"], local)

    return Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")


def chunk(tag, data):
    pad = b"\0" if len(data) % 2 else b""
    return tag + struct.pack("<I", len(data)) + data + pad


def list_chunk(kind, data):
    return b"LIST" + struct.pack("<I", len(data) + 4) + kind + data + (b"\0" if len(data) % 2 else b"")


def write_avi(frames):
    frame_count = len(frames)
    max_size = max(len(frame) for frame in frames)
    us_per_frame = int(1_000_000 / FPS)

    avih = struct.pack(
        "<IIIIIIIIII4I",
        us_per_frame,
        max_size * FPS,
        0,
        0x10,
        frame_count,
        0,
        1,
        max_size,
        WIDTH,
        HEIGHT,
        0,
        0,
        0,
        0,
    )
    strh = struct.pack(
        "<4s4sIHHIIIIIIIIhhhh",
        b"vids",
        b"MJPG",
        0,
        0,
        0,
        0,
        1,
        FPS,
        0,
        frame_count,
        max_size,
        0xFFFFFFFF,
        0,
        0,
        0,
        WIDTH,
        HEIGHT,
    )
    strf = struct.pack(
        "<IIIHHIIIIII",
        40,
        WIDTH,
        HEIGHT,
        1,
        24,
        int.from_bytes(b"MJPG", "little"),
        WIDTH * HEIGHT * 3,
        0,
        0,
        0,
        0,
    )

    hdrl = list_chunk(b"hdrl", chunk(b"avih", avih) + list_chunk(b"strl", chunk(b"strh", strh) + chunk(b"strf", strf)))

    movi_data = bytearray()
    index_entries = []
    offset = 4
    for frame in frames:
        frame_chunk = chunk(b"00dc", frame)
        index_entries.append((b"00dc", 0x10, offset, len(frame)))
        movi_data.extend(frame_chunk)
        offset += len(frame_chunk)

    movi = list_chunk(b"movi", bytes(movi_data))
    idx_data = b"".join(struct.pack("<4sIII", tag, flags, off, size) for tag, flags, off, size in index_entries)
    body = hdrl + movi + chunk(b"idx1", idx_data)
    with open(OUTPUT, "wb") as f:
        f.write(b"RIFF" + struct.pack("<I", len(body) + 4) + b"AVI " + body)


def main():
    total = sum(slide["duration"] for slide in SLIDES)
    frame_total = int(total * FPS)
    frames = []
    for frame_no in range(frame_total):
        image = render(frame_no / FPS, total)
        buffer = BytesIO()
        image.save(buffer, format="JPEG", quality=86, optimize=True)
        frames.append(buffer.getvalue())
    write_avi(frames)
    print(OUTPUT)


if __name__ == "__main__":
    main()

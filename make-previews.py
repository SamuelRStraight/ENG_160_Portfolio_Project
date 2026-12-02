
from pathlib import Path
import fitz

root = Path(__file__).resolve().parent
documents = root / "documents"
images = root / "images"

images.mkdir(exist_ok=True)

files = {
    "Deliverable - Instructions_Revised.pdf": "instructions.jpg",
    "Track Your Work Hours_Revised.pdf": "flyer.jpg",
    "Deliverable - Recommendation Memo_Revised.pdf": "recommendation-memo.jpg",
    "ShiftSync_User_Manual_Revised.pdf": "shiftsync-user-manual.jpg",
    "Resume_Sam_Straight_Revised.pdf": "resume.jpg"
}

for pdf_name, image_name in files.items():
    pdf_path = documents / pdf_name
    image_path = images / image_name

    if not pdf_path.exists():
        print(f"Missing: {pdf_name}")
        continue

    with fitz.open(pdf_path) as pdf:
        page = pdf[0]
        preview = page.get_pixmap(matrix=fitz.Matrix(2, 2))
        preview.save(str(image_path))

    print(f"Created: {image_name}")

print("Finished generating previews.")

from pathlib import Path
import cv2

def resize_image(input_path: Path, output_path: Path, scale_percent: int) -> None:
    if scale_percent <= 0:
        raise ValueError("Scale percent must be greater than 0.")

    img = cv2.imread(str(input_path), cv2.IMREAD_UNCHANGED)
    if img is None:
        raise FileNotFoundError(f"Could not read image: {input_path}")

    original_height, original_width = img.shape[:2]
    new_width = int(original_width * scale_percent / 100)
    new_height = int(original_height * scale_percent / 100)

    if new_width <= 0 or new_height <= 0:
        raise ValueError("Calculated dimensions are invalid.")

    # Better interpolation choice based on direction of scaling
    if scale_percent < 100:
        interpolation = cv2.INTER_AREA
    else:
        interpolation = cv2.INTER_CUBIC

    resized = cv2.resize(img, (new_width, new_height), interpolation=interpolation)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    success = cv2.imwrite(str(output_path), resized)
    if not success:
        raise IOError(f"Could not save resized image to: {output_path}")

    print(f"Original size : {original_width} x {original_height}")
    print(f"Resized size  : {new_width} x {new_height}")
    print(f"Saved to      : {output_path}")


def main() -> None:
    print("=== Image Resizer ===")
    filename = input("Enter image file name from input folder (example: photo.jpg): ").strip()
    scale_percent = int(input("Enter resize percentage (example: 50 or 150): ").strip())

    input_path = Path(filename)
    output_path = Path("output") / f"resized_{filename}"

    resize_image(input_path, output_path, scale_percent)


if __name__ == "__main__":
    main()
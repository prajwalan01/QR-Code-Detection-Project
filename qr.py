import cv2, os

# Input and output folders
input_folder = r"F:\qr_assigment_prrajwal\images"
output_folder = r"F:\qr_assigment_prrajwal\detected_qr"
os.makedirs(output_folder, exist_ok=True)

# Counters for reporting
found, missing = 0, 0

print("Starting QR code detection...\n")  # Human-style start print

# Loop through all images
for f in os.listdir(input_folder):
    if f.lower().endswith((".png", ".jpg", ".jpeg")):
        img_path = os.path.join(input_folder, f)
        img = cv2.imread(img_path)

        if img is None:
            print(f"Oops! Cannot read {f}, skipping...")
            continue

        # Initialize QR code detector
        detector = cv2.QRCodeDetector()
        data, bbox, _ = detector.detectAndDecode(img)

        if data:
            print(f"{f}: QR detected -> {data}")
            found += 1

            # Draw bounding box if detected
            if bbox is not None:
                bbox = bbox.astype(int)
                for i in range(len(bbox[0])):
                    start_point = tuple(bbox[0][i])
                    end_point = tuple(bbox[0][(i+1) % len(bbox[0])])
                    cv2.line(img, start_point, end_point, (0, 255, 0), 2)

            # Save the image with QR code
            cv2.imwrite(os.path.join(output_folder, f), img)
        else:
            print(f"{f}: No QR code")
            missing += 1

# Final human-style summary
print("\nProcessing complete!")
print(f"Total images with QR codes: {found}")
print(f"Total images without QR codes: {missing}")
print(f"Check the folder '{output_folder}' for images with detected QR codes.")

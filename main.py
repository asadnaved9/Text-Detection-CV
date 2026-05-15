import cv2
import easyocr
import matplotlib.pyplot as plt
import numpy as np
import os
import sys
import warnings

# Suppress annoying warnings
warnings.filterwarnings("ignore", category=UserWarning)

def main():
    try:
        print("--- Text Detection Script Started ---", flush=True)
        
        # Define paths relative to this script
        script_dir = os.path.dirname(os.path.abspath(__file__))
        data_dir = os.path.join(script_dir, 'data')
        results_dir = os.path.join(script_dir, 'results')
        
        # Create results directory if it doesn't exist
        if not os.path.exists(results_dir):
            os.makedirs(results_dir)
            print(f"Created directory: {results_dir}")

        image_name = 'test2.png'
        image_path = os.path.join(data_dir, image_name)

        if not os.path.exists(image_path):
            print(f"Error: Image not found at {image_path}", flush=True)
            return

        print(f"1. Loading image: {image_path}", flush=True)
        img = cv2.imread(image_path)
        
        if img is None:
            print("Error: Could not decode image.", flush=True)
            return

        # Instance text detector
        print("2. Initializing EasyOCR reader (this may take a moment)...", flush=True)
        reader = easyocr.Reader(['en'], gpu=False)

        # Detect text on image
        print("3. Detecting text in image...", flush=True)
        text_results = reader.readtext(img)

        threshold = 0.25
        
        # Draw bbox and text
        count = 0
        print(f"4. Processing results (Threshold: {threshold})...", flush=True)
        for res in text_results:
            bbox, text, score = res

            if score > threshold:
                count += 1
                print(f"   [+] Found: '{text}' (Confidence: {score:.2f})", flush=True)
                
                # Convert bbox points to integers
                p1 = tuple(map(int, bbox[0]))
                p2 = tuple(map(int, bbox[2]))
                
                cv2.rectangle(img, p1, p2, (0, 255, 0), 5)
                cv2.putText(img, text, p1, cv2.FONT_HERSHEY_COMPLEX, 0.65, (255, 0, 0), 2)

        # Display and Save result
        print(f"5. Saving result with {count} detections...", flush=True)
        plt.figure(figsize=(12, 8))
        plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
        plt.axis('off')
        plt.title(f'Detected {count} text regions in {image_name}')
        
        # Save output
        output_filename = f"result_{image_name}"
        output_path = os.path.join(results_dir, output_filename)
        plt.savefig(output_path, bbox_inches='tight')
        print(f"Success! Result saved to: {output_path}")
        
        # Still show it if in an interactive environment
        print("--- Opening image window (Close it to finish) ---", flush=True)
        plt.show()

        print("--- Script Finished Successfully ---", flush=True)

    except Exception as e:

        print(f"\nFATAL ERROR: {e}", flush=True)
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()



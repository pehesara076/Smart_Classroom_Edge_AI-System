import os
import cv2

for i in range(0):
    video_path = f"medium_videos/MEDIUM{i}.MOV"
    output_folder = f"extracted_frames_medium{i}"

    os.makedirs(output_folder, exist_ok=True)

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print(f"Error: Couldn't open video file {video_path}")
        continue

    # Retrieve original video FPS (float gives better precision for division)
    video_fps = cap.get(cv2.CAP_PROP_FPS)
    if video_fps <= 0:
        video_fps = 15.0

    target_fps = 3
    # Calculate how many original frames to skip between saves
    frame_interval = max(1, round(video_fps / target_fps))

    frame_count = 0
    saved_count = 0

    print(
        f"Processing MEDIUM{i}.MOV | Video FPS: {video_fps:.2f} | Extracting ~{target_fps} FPS..."
    )

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        # Save a frame every `frame_interval` frames
        if frame_count % frame_interval == 0:
            frame_name = os.path.join(output_folder, f"frame_{saved_count:04d}.jpg")
            cv2.imwrite(frame_name, frame)
            saved_count += 1

        frame_count += 1

    # Moved OUTSIDE the while loop:
    cap.release()
    print(f"Done! Saved {saved_count} frames to '{output_folder}'.\n")
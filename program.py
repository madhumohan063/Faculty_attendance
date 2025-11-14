# program.py
import face_recognition
import cv2
import numpy as np
import csv
from datetime import datetime

def capture_attendance():
    video_capture = cv2.VideoCapture(0)

    # Placeholder for image filenames, replace these with your actual filenames
    elon_image = face_recognition.load_image_file("photos/elon.jpg")
    jeff_image = face_recognition.load_image_file("photos/jeff.jpg")
    putin_image = face_recognition.load_image_file("photos/putin.jpg")
    kabib_image = face_recognition.load_image_file("photos/kabib.jpg")
    madhu_image = face_recognition.load_image_file("photos/madhu.jpg")
    varun_image = face_recognition.load_image_file("photos/varun.jpg")
    kishore_image = face_recognition.load_image_file("photos/kishore.jpg")

    elon_encoding = face_recognition.face_encodings(elon_image)[0]
    jeff_encoding = face_recognition.face_encodings(jeff_image)[0]
    putin_encoding = face_recognition.face_encodings(putin_image)[0]
    kabib_encoding = face_recognition.face_encodings(kabib_image)[0]
    madhu_encoding = face_recognition.face_encodings(madhu_image)[0]
    varun_encoding = face_recognition.face_encodings(varun_image)[0]
    kishore_encoding = face_recognition.face_encodings(kishore_image)[0]

    known_face_encoding = [elon_encoding, jeff_encoding, putin_encoding, kabib_encoding, madhu_encoding, varun_encoding, kishore_encoding]

    known_faces_names = ["elon", "jeff", "putin", "kabib", "madhu", "varun", "kishore"]

    students = known_faces_names.copy()

    face_locations = []
    face_encodings = []
    face_names = []
    s = True

    now = datetime.now()
    current_date = now.strftime("%Y-%m-%d")
    current_time = now.strftime("%H:%M:%S")

    f = open(current_date + '.csv', 'w+', newline='')
    lnwriter = csv.writer(f)

    # Write header row
    lnwriter.writerow(["Name", "DateTime"])

    while True:
        _, frame = video_capture.read()
        small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
        rgb_small_frame = small_frame[:, :, ::-1]

        if s:
            face_locations = face_recognition.face_locations(rgb_small_frame)
            face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)
            face_names = []

            for face_encoding in face_encodings:
                matches = face_recognition.compare_faces(known_face_encoding, face_encoding)
                name = ""
                face_distance = face_recognition.face_distance(known_face_encoding, face_encoding)
                best_match_index = np.argmin(face_distance)

                if matches[best_match_index]:
                    name = known_faces_names[best_match_index]

                face_names.append(name)

                if name in known_faces_names:
                    font = cv2.FONT_HERSHEY_SIMPLEX
                    bottomLeftCornerOfText = (10, 100)
                    fontScale = 1.5
                    fontColor = (255, 0, 0)
                    thickness = 3
                    lineType = 2

                    cv2.putText(frame, name + ' Present', bottomLeftCornerOfText, font, fontScale, fontColor, thickness,
                                lineType)

                    if name in students:
                        students.remove(name)
                        print(students)
                        lnwriter.writerow([name, f"{current_date} {current_time}"])
                        f.flush()  # Flush the buffer to ensure immediate writing

        cv2.imshow("attendance system", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    video_capture.release()
    cv2.destroyAllWindows()
    f.close()

    return "Attendance capture completed."

# If you need to run the capture_attendance function independently, you can call it here
if __name__ == '__main__':
    capture_attendance()

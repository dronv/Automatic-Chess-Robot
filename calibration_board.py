import cv2
import numpy as np

points = []

def click_event(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print(f"Point: {x}, {y}")
        points.append([x, y])

cap = cv2.VideoCapture(0)
ret, frame = cap.read()
clone = frame.copy()

cv2.imshow("Click 4 corners (TL, TR, BR, BL)", frame)
cv2.setMouseCallback("Click 4 corners (TL, TR, BR, BL)", click_event)

cv2.waitKey(0)
cv2.destroyAllWindows()

cap.release()

if len(points) == 4:
    pts1 = np.float32(points)
    pts2 = np.float32([[0,0],[800,0],[800,800],[0,800]])

    matrix = cv2.getPerspectiveTransform(pts1, pts2)
    warped = cv2.warpPerspective(clone, matrix, (800,800))

    cv2.imwrite("warped_board.jpg", warped)
    print("Warped image saved!")

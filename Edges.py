import cv2

cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()

    edges = cv2.Canny(img,100,100)

    cv2.imshow("Gay Camera", edges)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
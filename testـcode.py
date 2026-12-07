import cv2

cascade = cv2.CascadeClassifier('cascade.xml')

if cascade.empty():
    print("error cascade")
    exit()

image = cv2.imread('test_image.jpg')
if image is None:
    print("image not found")
    exit()

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

objects = cascade.detectMultiScale(gray, scaleFactor=1.05, minNeighbors=3, minSize=(20, 20))
print(f"{len(objects)} object(s) detected.")

for (x, y, w, h) in objects:
    cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)

cv2.imshow('Detection', image)
cv2.waitKey(0)
cv2.destroyAllWindows()


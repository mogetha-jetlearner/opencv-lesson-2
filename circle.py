import cv2

flower = cv2.imread("flower.png")

centre_point = (100,100)
radius = 50
color = (150,75,215)
thickness = -1

flower2 = cv2.circle(flower,centre_point,radius,color,thickness)
cv2.imshow("Circle on flower",flower2)

cv2.waitKey(0)
cv2.destroyAllWindows()
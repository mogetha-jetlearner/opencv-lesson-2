import cv2

flower = cv2.imread("flower.png")
start_point = (0,20)
end_point = (100,120)
color = (230,15,45)

#thickness -1 will fill the shape with color
thickness = -1

flower2 = cv2.rectangle(flower,start_point,end_point,color,thickness)
cv2.imshow("Rectangle on flower", flower2)

cv2.waitKey(0)
cv2.destroyAllWindows()
import cv2

flower = cv2.imread("flower.png")

#line
start_point = (20,40)
end_point = (400,400)
color = (245,12,54)
thickness = 12

#cv2.line()-> drawing line on the image
flower2 = cv2.line(flower,start_point,end_point,color,thickness)

cv2.imshow("Line on flower", flower2)
cv2.waitKey(0)
cv2.destroyAllWindows()
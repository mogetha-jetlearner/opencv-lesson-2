import cv2

flower = cv2.imread("flower.png")

font = cv2.FONT_HERSHEY_SIMPLEX
fontScale = 3
position = (120,75)
color = (150,35,210)
thickness = 5

flower2 = cv2.putText(flower,"This is a flower",position,font,fontScale,color,thickness)
cv2.imshow("Flower with Text",flower2)

cv2.waitKey(0)
cv2.destroyAllWindows()
class Mouse:
    leg = 4
    #Class attribute : thuộc tính (đặc điểm) của lớp

    favoriteFood = 'Cheese'

    def eat(self):
        #self là chính nó , là chính cái đối tượng đã dùng chức năng này
        # có self mới lấy được Object Attribute của đối tượng
        print("I want to get food,mic mic: ",self.favoriteFood)
        #self.favoriteFood là object attribute của chính đối tượng dùng chức năng này

#Object 1
mouseOne = Mouse()

print("Leg of mouse one: ", mouseOne.leg)
#In ra object attribute

#Object 2
mouseTwo = Mouse()
print("Favorite food of mouse two : ",mouseTwo.favoriteFood)

mouseTwo.favoriteFood = "Bánh mì"
#Assign object attribute to Bánh mì : gán thuộc tính của đối tượng là bánh mì
print("Favorite food of mouse two : ",mouseTwo.favoriteFood)

mouseOne.eat()
mouseTwo.eat()
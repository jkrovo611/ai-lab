name=input("你的名字")
year=input("当前年份")
age=int(input("你的年龄"))
print(f"你好,{name},{year}年你{age+1}岁。")

weight=float(input("你的体重为多少公斤"))
height=float(input("你的身高为多少米"))
bmi=weight/(height**2)
print(f"你的bmi为{bmi:.2f}")

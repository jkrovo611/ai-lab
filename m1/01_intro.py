name=input("你的名字")
birth=int(input("你的出生年份"))
print(f"你好,{name},2027年你{2027-birth}岁。")

weight=float(input("你的体重为多少公斤"))
height=float(input("你的身高为多少米"))
bmi=weight/(height**2)
print(f"你的bmi为{bmi:.2f}")

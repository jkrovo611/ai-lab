weight=float(input("你的体重为多少公斤"))
height=float(input("你的身高为多少米"))
bmi=weight/(height**2)
print(f"你的bmi为{bmi:.2f}")

if bmi<18.5：
    print("偏瘦")
elif bmi<24：
    print("正常")
elif bmi<28：
    print("偏重")
else：
    print("肥胖")

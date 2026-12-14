total_bmi=0
level_thin=0
level_normal=0
level_fat=0
level_over=0
for i in range(1,6):
    print("请注意问题单位")
    weight=float(input("你的体重为多少公斤"))
    height_cm=float(input("你的身高是多少厘米"))
    height=height_cm/100
    bmi=weight/(height**2)
    print(f"你的bmi为{bmi:.2f}")
    if bmi<18.5:
        print("偏瘦")
        level_thin += 1
    elif bmi<24:
        print("正常")
        level_normal +=1
    elif bmi<28:
        print("超重")
        level_fat +=1
    else:
        print("肥胖")
        level_over +=1
    total_bmi += bmi
print(f"总bmi为{total_bmi:.2f}")
print(f"平均bmi为{total_bmi/5:.2f}")
print(f"共有bmi偏瘦{level_thin}个")
print(f"共有bmi正常{level_normal}个")
print(f"共有bmi超重{level_fat}个")
print(f"共有bmi肥胖{level_over}个")

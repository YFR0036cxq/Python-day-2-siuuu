height =（float（input（"请输入身高"）））
weight =（float（input（"请输入体重"）））

BMI=weight/height*height

if BMI<18.5:
    print（"痩猴"）
elif BMI<=25:
    print（”正常"）
elif BMI<=32:
    print（"肥胖"）
else :
    print（"肥猪"）

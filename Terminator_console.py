print("开始你的表演,已启动 terminator console")
command=input("选择操作:")
match command:
    case "exit":
        print("so long,suckers!")
        exit()
    case "status":
        print("正在攻击iCloud与云上贵州服务器")
    case "Tim Cook"|"Larry Page"|"Elon Musk"|"Jensen Huang":
        print("I found you hahaha")
    case x if x.isdigit():
        power = int(x)
        if power < 50:
            print("未能攻破数据")
        if power > 50:
            print("成功窃取iCloud服务数据")
    case _:
        print("未能找到与输入文本匹配的命令")

import math
import csv
import random

def main():
    #ここ変えてください
    n = 100

    file_name = "n"+str(n)+".csv"
    save_datas = list()
    column = list()
    sum = 0
    column.append("sampling point")
    column.append("sin_wave")
    # for i in range(n):
    #     column.append("N"+str(i+1))
    column.append("ave_nN")
    column.append("SO"+str(n))
    save_datas.append(column)
    column = list()

    for i in range(128):
        #sin波生成
        column.append(i)
        column.append(math.sin(2*math.pi*i/128))
        for j in range(n):
            rand = boxMuller()
            # column.append(rand)
            sum += rand
        column.append(sum/n)
        sum = 0
        column.append(sum/n + math.sin(2*math.pi*i/128))

        save_datas.append(column)
        print(column)
        column = list()
    
    with open(file_name,mode="x",encoding="utf-8",newline="") as file:
        writer = csv.writer(file)
        try:
            writer.writerows(save_datas)
        except:
            print("error")
    return 0

def RAND():
    x = random.random()
    x = (x + 0.000001) / (0x7fff + 0.1)
    return x

def boxMuller():
    mu = 0.0
    sigma = 1.0
    return (math.sqrt(sigma) * math.sqrt(-2 * math.log(RAND()) * math.sin(2 * math.pi * RAND())) + mu)

if __name__ == '__main__':
    main()

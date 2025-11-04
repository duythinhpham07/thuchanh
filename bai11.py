#Nhập danh sách số, tính tổng các số chẵn trong danh sách.
def main():
    n = int(input())
    a = list(map(int, input().split()))
    tong_chan = sum(i for i in a if i % 2 == 0)
    print(tong_chan)
if __name__ == "__main__":
    main()
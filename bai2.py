#Nhập một chuỗi và kiểm tra xem chuỗi đó có đọc xuôi và đọc ngược giống nhau không.
def main():
    chuoi = input()
    chuoi_dao_nguoc = chuoi[::-1]
    if chuoi == chuoi_dao_nguoc:
        print("đối xứng")
    else:
        print("không đối xứng")
if __name__ == "__main__":
    main()


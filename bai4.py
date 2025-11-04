#Nhập một câu, chuyển mỗi từ trong câu thành chữ cái đầu viết hoa.
def main():
    cau = input()
    cac_tu = cau.split()
    cac_tu_viet_hoa = [tu.capitalize() for tu in cac_tu]
    cau_moi = ' '.join(cac_tu_viet_hoa)
    print()
    print(cau_moi)
if __name__ == "__main__":
    main()
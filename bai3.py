#Nhập một chuỗi tiếng Anh và đếm số lượng nguyên âm (a, e, i, o, u) và phụ âm.
def main():
    chuoi = input()
    nguyen_am = "aeiouAEIOU"
    dem_nguyen_am = 0
    dem_phu_am = 0
    for ky_tu in chuoi:
        if ky_tu.isalpha():
            if ky_tu in nguyen_am:
                dem_nguyen_am += 1
            else:
                dem_phu_am += 1
    print(f"Số lượng nguyên âm: {dem_nguyen_am}")
    print(f"Số lượng phụ âm: {dem_phu_am}")
if __name__ == "__main__":
    main()
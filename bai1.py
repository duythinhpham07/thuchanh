def main():
    chuoi = input()
    print(f"Độ dài chuỗi: {len(chuoi)}")
    dem_ky_tu = {}
    for ky_tu in chuoi:
        if ky_tu in dem_ky_tu:
            dem_ky_tu[ky_tu] += 1
        else:
            dem_ky_tu[ky_tu] = 1
    for ky_tu, so_lan in dem_ky_tu.items():
        print(f"Ký tự '{ky_tu}' xuất hiện {so_lan} lần")
if __name__ == "__main__":
    main()
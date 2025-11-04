def main():
    cau = input()
    dau_cau = '.,!?'
    for dau in dau_cau:
        cau = cau.replace(dau, '')
    danh_sach_tu = cau.split()
    dem_tu = {}
    for tu in danh_sach_tu:
        if tu in dem_tu:
            dem_tu[tu] += 1
        else:
            dem_tu[tu] = 1
    sap_xep = sorted(dem_tu.items(), key=lambda x: x[1], reverse=True)
    for tu, so_lan in sap_xep:
        print(f"Từ '{tu}' xuất hiện {so_lan} lần")
if __name__ == "__main__":
    main()
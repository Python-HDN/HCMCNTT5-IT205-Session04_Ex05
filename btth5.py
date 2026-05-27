def main ():
    total_bill = 0
    total_big_bill = 0
    total_price = 0
    choice = "c"
    while choice == "c":
        price_per_bill = int (input (f"Khách hàng {total_bill +1} - Nhập giá trị hóa đơn: "))
        total_price = total_price + price_per_bill
        total_bill += 1
        if price_per_bill > 1000000 :
            total_big_bill +=1
        choice = input ("Có muốn nhập tiếp không? (C/K): ").lower()
    print (f"Tổng số hóa đơn đã xử lý: {total_bill}")
    print (f"Tổng doanh thu ngày hôm nay: {total_price:,} VND")
    if total_bill > 0:
        print (f"Số hóa đơn lớn (>= 1,000,000VND): {total_big_bill} hóa đơn")
        percent = total_big_bill/total_bill*100
        print (f"Tỷ lệ hóa đơn lớn đạt: {percent:.2f}% trên tổng số đơn hàng")
    
if __name__ == "__main__":
    main()
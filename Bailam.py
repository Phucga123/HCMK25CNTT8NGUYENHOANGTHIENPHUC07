menu = """
1.Hiển thị nhật kí giao dịch
2.Thêm giao dịch mới
3.Cập nhập chứng từ giao dịch
4.Xóa giao dịch
5.Tìm kiếm giao dịch
6.Thống kê dòng tiền
7.Thoát chương trình.
"""
order =[id :="",reason :="",tor :="", ie := ""]
def display(order):
    print(order)
def add(order):
    id = str(input("Nhập id"))
    if id == "":
        print("Id không được để rỗng")
    if order[id]==id:
        print("Id không được trùng lặp")
    
while True:
    print (menu)
    select = int(input("Nhập lựa chọn của bạn:"))
    if select == 1:
        display(order)
    elif select == 2:
        
        add(order)
    elif select ==7:
        print("Thoát chương trình thành công")
        break
    
            
            
    

   
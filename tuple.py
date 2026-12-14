# tuple
# tuple là một kiểu dữ liệu lưu  nhiều phần tử có thứ tự, được viết trong () và immutable (không sửa, thêm hay xóa phần tử được)
# Khi nào nên dùng tuple thay vì list
#  + Dữ liệu cố định: Tọa độ (x,y), ngày tháng, cấu hình không muốn bị sửa nhầm
#  + Làm key của dict hoặc phần tử của set: Chỉ khi mọi phần tử bên trong tuple đều có thể hash (ví dụ không chứa list)
#  + Tối ưu hiệu năng: Truy xuất nhanh hơn và tốn ít bộ nhớ hơn list
coordinates = (123, 456)
list_tuple = [coordinates, 1, "Tuyến"]
# coordinates[0]

print(list_tuple)
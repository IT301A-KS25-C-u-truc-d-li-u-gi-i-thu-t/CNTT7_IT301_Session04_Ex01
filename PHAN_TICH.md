Phân tích và thiết kế: thẻ thành viên Highlands
1. Input / Output
Chức năng	Dữ liệu nhập (kiểu)	Kết quả in ra khi hợp lệ	Thông báo trong các bẫy
Xem lịch sử và điểm	Danh sách hóa đơn list[int]	Danh sách hóa đơn, tổng điểm và hạng thẻ	Chưa có hóa đơn nào. nếu danh sách rỗng
Thêm hóa đơn	Số tiền dạng str	Đã thêm hóa đơn <tiền>. Điểm mới: <p>.	Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000
Đếm hóa đơn lớn	Ngưỡng dạng str	Có <k> hóa đơn từ <ngưỡng> trở lên.	Lỗi: Ngưỡng phải là số nguyên dương
Hóa đơn lớn nhất	Danh sách hóa đơn list[int]	Hóa đơn lớn nhất: <tiền>	Chưa có hóa đơn nào. nếu danh sách rỗng
Thoát	Lựa chọn "5"	Cảm ơn quý khách. Hẹn gặp lại!	Không có
Menu sai	Lựa chọn ngoài 1–5	Không có	Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.

Hóa đơn dưới 10.000đ được 0 điểm, đúng 10.000đ được 1 điểm. Khi đếm hóa đơn lớn, hóa đơn có số tiền bằng ngưỡng vẫn được tính.
2. Luồng chương trình
1. Khởi tạo danh sách hóa đơn bằng hàm make_bills().
2. Hiển thị menu gồm 5 chức năng.
3. Nhập lựa chọn từ người dùng.
4. Xử lý theo lựa chọn:
   - Chọn 1: Hiển thị lịch sử, tính tổng điểm và xác định hạng thẻ.
   - Chọn 2: Nhập số tiền, kiểm tra hợp lệ rồi thêm vào cuối danh sách.
   - Chọn 3: Nhập ngưỡng, kiểm tra hợp lệ rồi đếm số hóa đơn đạt ngưỡng.
   - Chọn 4: Tìm và hiển thị hóa đơn lớn nhất.
   - Chọn 5: In lời cảm ơn và kết thúc chương trình.
   - Nhập sai: In thông báo lỗi.
5. Quay lại menu sau khi thực hiện chức năng, trừ khi chọn thoát.
3. Ba hàm đệ quy
Hàm	Trường hợp cơ sở	Bước đệ quy	Vì sao dừng
total_points	List rỗng trả về 0	Tính điểm phần tử đầu rồi cộng với tổng điểm của phần còn lại	Mỗi lần gọi giảm một phần tử
count_big	List rỗng trả về 0	Nếu phần tử đầu lớn hơn hoặc bằng ngưỡng thì cộng 1, sau đó đếm tiếp phần còn lại	Mỗi lần gọi giảm một phần tử
largest	List rỗng trả về None, list có một phần tử trả về phần tử đó	So sánh phần tử đầu với giá trị lớn nhất của phần còn lại	List nhỏ dần đến trường hợp cơ sở

Chuỗi lời gọi của total_points([45000, 120000, 59000])
Công thức đệ quy:
def total_points(bills):    if not bills:        return 0    return bills[0] // 10000 + total_points(bills[1:])



Quá trình gọi đệ quy:
total_points([45000, 120000, 59000])

4 + total_points([120000, 59000])


total_points([120000, 59000])

12 + total_points([59000])


total_points([59000])

5 + total_points([])


total_points([])

return 0 — Điều kiện dừng


Quá trình trả kết quả ngược trở lại0

5 + 0 = 5

12 + 5 = 17

4 + 17 = 21 điểm


Kết quả cuối cùng là 21 điểm.
4. Hội viên có 5.000 hóa đơn
Nếu hội viên có 5.000 hóa đơn thì cả ba hàm đệ quy có thể gặp lỗi:
RecursionError: maximum recursion depth exceeded



Nguyên nhân:
- Mỗi lần gọi đệ quy chỉ giảm một phần tử trong danh sách.
- Với 5.000 hóa đơn, hàm cần gọi đệ quy khoảng 5.000 lần.
- Python mặc định thường giới hạn độ sâu đệ quy khoảng 1.000.
- Mỗi lần gọi hàm cần lưu thông tin vào ngăn xếp, gây tốn bộ nhớ.
- Việc sử dụng bills[1:] còn tạo ra danh sách mới sau mỗi lần gọi, gây tốn thêm thời gian và bộ nhớ.
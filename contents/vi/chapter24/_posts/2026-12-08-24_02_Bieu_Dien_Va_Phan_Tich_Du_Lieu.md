---
layout: post
title: "Biểu diễn và phân tích dữ liệu"
chapter: '24'
order: 2
lang: vi
categories:
- chapter24
lesson_type: required
excerpt: "Cách lựa chọn biểu đồ phù hợp với mục đích phân tích và nhận diện biểu đồ bị bóp méo gây hiểu lầm."
---

Cùng một bảng số liệu, nếu vẽ biểu đồ cột bắt đầu từ $0$ sẽ cho thấy sự tăng nhẹ nhàng, nhưng chỉ cần cắt bỏ phần dưới và cho trục đứng bắt đầu từ $95$, một mức tăng $2\%$ nhỏ xíu bỗng trông như nhảy vọt gấp năm lần! Học cách **chọn biểu đồ đúng** và **đọc biểu đồ tỉnh táo** giúp ta không bị đánh lừa bởi những con số.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- lựa chọn loại biểu đồ phù hợp nhất (biểu đồ tranh, cột, cột kép, quạt tròn, đoạn thẳng) cho từng loại dữ liệu;
- chuyển đổi dữ liệu giữa bảng thống kê và các dạng biểu đồ;
- phát hiện các yếu tố gây hiểu lầm trên biểu đồ (cắt gốc $0$, chia tỉ lệ trục không đều, diện tích hình vẽ sai tỉ lệ).

</div>

## Chọn biểu đồ phù hợp

| Mục tiêu trình bày | Loại biểu đồ nên chọn |
|---|---|
| So sánh số lượng giữa các nhóm | **Biểu đồ cột** (hoặc **biểu đồ tranh** nếu số tròn nhỏ) |
| So sánh song song hai bộ dữ liệu | **Biểu đồ cột kép** |
| Thể hiện tỉ trọng (%) trong tổng thể | **Biểu đồ hình quạt tròn** |
| Theo dõi xu hướng thay đổi theo thời gian | **Biểu đồ đoạn thẳng** |

## Phát hiện biểu đồ gây hiểu lầm

<div class="content-box warning-box textbook-block" markdown="1">
**Ba cái bẫy hay gặp trên biểu đồ:**
1. **Trục đứng không bắt đầu từ $0$:** làm phóng đại mức chênh lệch giữa các cột.
2. **Khoảng chia thời gian trên trục ngang không đều:** đặt năm 2020, 2021, 2025 cách đều nhau làm sai lệch tốc độ tăng trưởng trên biểu đồ đoạn thẳng.
3. **Phóng to hình ảnh theo cả chiều rộng lẫn chiều cao:** nếu số lượng gấp đôi mà vẽ biểu tượng cao gấp đôi và rộng gấp đôi, diện tích hình vẽ sẽ gấp $4$ lần!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Doanh thu năm 2024 là $100$ tỉ và năm 2025 là $105$ tỉ. Nếu một biểu đồ cột bắt đầu trục đứng ở mốc $98$ tỉ:
- Cột 2024 cao $100 - 98 = 2$ đơn vị; cột 2025 cao $105 - 98 = 7$ đơn vị.
- Nhìn bằng mắt, cột 2025 cao gấp $3{,}5$ lần cột 2024, dù thực tế doanh thu chỉ tăng $5\%$!
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Nên chọn biểu đồ nào để biểu diễn: a) Tỉ lệ phần trăm các loại khí trong không khí; b) Sự thay đổi số người dùng internet ở Việt Nam từ 2015 đến 2025?

<details>
<summary>Đáp án</summary>

a) Biểu đồ hình quạt tròn.
b) Biểu đồ đoạn thẳng (theo dõi xu hướng qua các năm).

</details>

**Bài tập 2 (Thông hiểu).** Một biểu đồ cột vẽ doanh số tháng 1 ($50$ triệu) và tháng 2 ($60$ triệu), nhưng người vẽ cho trục đứng bắt đầu từ $40$ triệu. Tỉ lệ chiều cao trên hình vẽ giữa tháng 2 và tháng 1 là bao nhiêu, trong khi tỉ lệ thực tế là bao nhiêu?

<details>
<summary>Đáp án</summary>

- Trên hình vẽ: $\dfrac{60 - 40}{50 - 40} = \dfrac{20}{10} = 2$ (cao gấp $2$ lần).
- Thực tế: $\dfrac{60}{50} = 1{,}2$ (chỉ nhiều hơn $20\%$).

</details>

**Bài tập 3 (Vận dụng).** Để so sánh điểm trung bình $4$ môn (Toán, Văn, Anh, KHTN) của học kì I và học kì II của lớp 8A, nên dùng loại biểu đồ nào và cần vẽ mấy trục?

<details>
<summary>Đáp án</summary>

Nên dùng **biểu đồ cột kép** (mỗi môn gồm $2$ cột đứng cạnh nhau cho HK I và HK II, có màu khác nhau và chú giải rõ), vẽ trên hệ $2$ trục vuông góc (trục ngang ghi tên $4$ môn, trục đứng ghi điểm số từ $0$ đến $10$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Chọn biểu đồ theo mục đích: cột (so sánh), quạt tròn (cơ cấu %), đoạn thẳng (xu hướng thời gian).
- Luôn kiểm tra **gốc $0$** và **độ đều của vạch chia** trên cả hai trục trước khi tin vào ấn tượng thị giác của biểu đồ.
</div>

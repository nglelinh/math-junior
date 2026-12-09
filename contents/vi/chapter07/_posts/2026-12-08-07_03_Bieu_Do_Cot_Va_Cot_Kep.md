---
layout: post
title: "Biểu đồ cột và biểu đồ cột kép"
chapter: '07'
order: 3
lang: vi
categories:
- chapter07
lesson_type: required
excerpt: "Cách đọc, vẽ biểu đồ cột và biểu đồ cột kép để so sánh số liệu giữa các nhóm hoặc qua các mốc thời gian."
---

Khi số liệu lớn hoặc lẻ (như $137$, $248$, $92$) thì biểu đồ tranh trở nên khó vẽ và khó đọc chính xác. Lúc này, **biểu đồ cột** là công cụ chuẩn xác nhất — và khi muốn so sánh hai đối tượng song song (như điểm trung bình năm ngoái và năm nay), ta ghép hai cột cạnh nhau thành **biểu đồ cột kép**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- đọc chính xác số liệu từ biểu đồ cột và biểu đồ cột kép;
- vẽ biểu đồ cột với trục đứng chia đều vạch từ $0$ và độ rộng các cột bằng nhau;
- so sánh, nhận xét xu hướng tăng giảm hoặc chênh lệch giữa hai nhóm trên biểu đồ cột kép.

</div>

## Biểu đồ cột

Để vẽ một biểu đồ cột rõ ràng, không gây hiểu nhầm:
1. Vẽ hai trục vuông góc: trục ngang ghi tên các đối tượng/nhóm; trục đứng biểu diễn số liệu, **bắt đầu từ $0$** với các khoảng chia đều nhau.
2. Các cột có **chiều rộng bằng nhau** và khoảng cách giữa các cột đều nhau.
3. Ghi rõ tên biểu đồ, đơn vị ở trục đứng và giá trị trên đỉnh mỗi cột.

## Biểu đồ cột kép

Khi cần so sánh hai bộ số liệu trên cùng các đối tượng (ví dụ: số học sinh nam và nữ ở từng câu lạc bộ, hoặc doanh thu quý I và quý II), ta đặt hai cột sát cạnh nhau cho mỗi đối tượng với **hai màu khác nhau** kèm **chú giải** rõ ràng.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Số huy chương của hai lớp 6A và 6B tại Hội khoẻ Phù Đổng:
- Vàng: 6A ($4$), 6B ($3$).
- Bạc: 6A ($5$), 6B ($6$).
- Đồng: 6A ($3$), 6B ($5$).

Nhìn trên biểu đồ cột kép, ta thấy ngay lớp 6A nhiều huy chương Vàng hơn, còn lớp 6B nhiều huy chương Bạc và Đồng hơn; tổng huy chương của 6B ($14$) nhiều hơn 6A ($12$).
</div>

## Minh hoạ: Tạo biểu đồ cột từ bảng số liệu

Hãy thử thay đổi tên nhóm và giá trị trong bảng bên trái để xem chiều cao các cột và tỷ lệ trục đứng tự động cập nhật như thế nào:

{% include interactive-frame.html path="interactives/chapter07/bar-chart-builder.html" title="Minh hoạ: Vẽ biểu đồ cột từ bảng số liệu" description="Nhập số liệu và quan sát biểu đồ cột tự động dựng theo trục chia đều." height="420px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Vì sao trục đứng của biểu đồ cột thông thường nên bắt đầu từ số $0$?

<details>
<summary>Đáp án</summary>

Nếu trục đứng không bắt đầu từ $0$ (ví dụ cắt từ $50$), sự chênh lệch chiều cao giữa cột $52$ và cột $56$ sẽ bị phóng đại gấp nhiều lần so với thực tế, dễ gây hiểu nhầm cho người đọc.

</details>

**Bài tập 2 (Thông hiểu).** Một biểu đồ cột kép thống kê số lượng sách Toán và Văn bán được trong $3$ tháng: Tháng 1 (Toán $120$, Văn $95$), Tháng 2 (Toán $150$, Văn $110$), Tháng 3 (Toán $140$, Văn $130$). Tháng nào chênh lệch giữa số sách Toán và Văn là lớn nhất?

<details>
<summary>Đáp án</summary>

- Tháng 1: $120 - 95 = 25$ quyển.
- Tháng 2: $150 - 110 = 40$ quyển.
- Tháng 3: $140 - 130 = 10$ quyển.
Chênh lệch lớn nhất là ở **Tháng 2** ($40$ quyển).

</details>

**Bài tập 3 (Vận dụng).** Tổng số học sinh tham gia câu lạc bộ của một khối là $120$ bạn, gồm $4$ câu lạc bộ: Tin học ($35$ bạn), Robotics ($25$ bạn), Mỹ thuật ($20$ bạn) và Thể thao. Tính số học sinh tham gia câu lạc bộ Thể thao và tỷ lệ phần trăm của nhóm này.

<details>
<summary>Đáp án</summary>

Số học sinh câu lạc bộ Thể thao: $120 - (35 + 25 + 20) = 40$ bạn.
Tỷ lệ phần trăm: $\dfrac{40}{120} \cdot 100\% \approx 33{,}3\%$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Biểu đồ cột có các cột rộng bằng nhau, trục đứng chia đều và nên bắt đầu từ $0$.
- Biểu đồ cột kép đặt hai cột khác màu cạnh nhau để so sánh trực tiếp hai bộ dữ liệu trên cùng nhóm đối tượng.
</div>

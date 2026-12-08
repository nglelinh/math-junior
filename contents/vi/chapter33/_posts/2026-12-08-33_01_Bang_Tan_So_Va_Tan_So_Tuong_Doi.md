---
layout: post
title: "Bảng tần số và bảng tần số tương đối"
chapter: '33'
order: 1
lang: vi
categories:
- chapter33
lesson_type: required
excerpt: "Khái niệm tần số, tần số tương đối (tỉ lệ phần trăm), cách lập bảng và vẽ biểu đồ tần số, tần số tương đối."
---

Một cửa hàng bán $40$ đôi giày trong tuần, trong đó có $16$ đôi cỡ $39$. Con số $16$ cho biết **tần số** (số lần xuất hiện), còn $\dfrac{16}{40} = 40\%$ cho biết **tần số tương đối** — tỉ trọng của cỡ giày đó so với toàn bộ doanh số bán ra.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- lập được **bảng tần số** và **bảng tần số tương đối** từ một mẫu dữ liệu rời rạc;
- chuyển đổi qua lại giữa tần số $m_i$ và tần số tương đối $f_i = \dfrac{m_i}{N} \cdot 100\%$;
- đọc và vẽ biểu đồ tần số (biểu đồ cột) và biểu đồ tần số tương đối (cột hoặc hình quạt tròn).

</div>

## Tần số và tần số tương đối

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tần số và tần số tương đối).** Trong một mẫu dữ liệu kích thước $N$:
- Số lần xuất hiện của một giá trị $x_i$ gọi là **tần số** $m_i$ của giá trị đó (tổng các tần số luôn bằng $N$).
- Tỉ số $f_i = \dfrac{m_i}{N}$ (thường viết dưới dạng phần trăm $\dfrac{m_i}{N} \cdot 100\%$) gọi là **tần số tương đối** của $x_i$ (tổng các tần số tương đối luôn bằng $100\%$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Điểm kiểm tra Toán của $20$ học sinh tổ 1 gồm: điểm $7$ ($4$ bạn), điểm $8$ ($10$ bạn), điểm $9$ ($4$ bạn), điểm $10$ ($2$ bạn). Lập bảng tần số và tần số tương đối:

| Điểm ($x_i$) | $7$ | $8$ | $9$ | $10$ | Cộng |
|---|---|---|---|---|---|
| **Tần số ($m_i$)** | $4$ | $10$ | $4$ | $2$ | $N = 20$ |
| **Tần số tương đối ($f_i$)** | $20\%$ | $50\%$ | $20\%$ | $10\%$ | $100\%$ |
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Một mẫu dữ liệu có $N = 50$ giá trị, trong đó giá trị $A$ xuất hiện $15$ lần. Tính tần số tương đối của $A$.

<details>
<summary>Đáp án</summary>

$f_A = \dfrac{15}{50} \cdot 100\% = 30\%$.

</details>

**Bài tập 2 (Thông hiểu).** Trên biểu đồ tần số tương đối của $40$ học sinh chọn môn tự chọn: Tin học chiếm $35\%$, Nhạc chiếm $25\%$, còn lại là Mỹ thuật. Tính tần số (số học sinh) của mỗi môn.

<details>
<summary>Đáp án</summary>

- Tin học: $40 \cdot 35\% = 14$ học sinh.
- Nhạc: $40 \cdot 25\% = 10$ học sinh.
- Mỹ thuật ($40\%$): $40 - 14 - 10 = 16$ học sinh.

</details>

**Bài tập 3 (Vận dụng).** Khảo sát số lỗi chính tả trong một bài văn của $25$ học sinh, thu được bảng tần số: $0$ lỗi ($10$ bạn), $1$ lỗi ($8$ bạn), $2$ lỗi ($x$ bạn), $3$ lỗi ($2$ bạn). Tìm $x$ và tần số tương đối của nhóm học sinh mắc từ $2$ lỗi trở lên.

<details>
<summary>Đáp án</summary>

$10 + 8 + x + 2 = 25 \implies x = 5$ bạn.
Số bạn mắc từ $2$ lỗi trở lên là $5 + 2 = 7$ bạn $\implies$ tần số tương đối là $\dfrac{7}{25} \cdot 100\% = 28\%$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Tần số $m_i$ là số lần đếm ($\sum m_i = N$); tần số tương đối $f_i = \dfrac{m_i}{N} \cdot 100\%$ ($\sum f_i = 100\%$).
</div>

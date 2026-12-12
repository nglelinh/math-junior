---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay – Giải bài toán 104 (USAMO 1978) & Đề bài toán 106"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-104-106"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu (Hà Nội)"
issue: 576
month: 6
year: 2025
magazine_pages: "45"
pages: "45"
lang: vi
permalink: /thtt/576/du-lich-the-gioi-qua-cac-bai-toan-hay-104-106/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

**BÀI TOÁN 104 (USAMO 1978).** *Cho các số thực $a, b, c, d, e$ thỏa mãn các điều kiện: $a + b + c + d + e = 8$ và $a^2 + b^2 + c^2 + d^2 + e^2 = 16$. Tìm giá trị lớn nhất và nhỏ nhất của $a$.*

## Lời giải

**Cách 1.** Từ $a + b + c + d + e = 8$ suy ra $b + c + d + e = 8 - a$. Đặt $x = \dfrac{8 - a}{4}$ ($x$ là trung bình cộng của $4$ số $b, c, d, e$), $b = x + b_1$, $c = x + c_1$, $d = x + d_1$, $e = x + e_1$. Khi đó $b_1 + c_1 + d_1 + e_1 = 0$ và

$$16 = a^2 + 4x^2 + b_1^2 + c_1^2 + d_1^2 + e_1^2 \ge a^2 + 4x^2 = a^2 + \frac{(8 - a)^2}{4} \qquad (1)$$

hay $5a^2 - 16a \le 0 \Leftrightarrow a(5a - 16) \le 0$. Vì vậy $0 \le a \le \dfrac{16}{5}$. Ta có:
- $a = 0$ khi $b = c = d = e = 2$.
- $a = \dfrac{16}{5}$ khi $b = c = d = e = \dfrac{6}{5}$.

Vậy $\min a = 0$, $\max a = \dfrac{16}{5}$.

**Cách 2.** Theo bất đẳng thức Bunyakovsky ta có:

$$(8 - a)^2 = (b + c + d + e)^2 \le 4(b^2 + c^2 + d^2 + e^2) = 4(16 - a^2)$$

$$\Leftrightarrow 5a^2 - 16a \le 0 \Leftrightarrow a(5a - 16) \le 0 \Leftrightarrow 0 \le a \le \frac{16}{5}.$$

- $a = 0$ khi $b = c = d = e = 2$.
- $a = \dfrac{16}{5}$ khi $b = c = d = e = \dfrac{6}{5}$.

Vậy $\min a = 0$, $\max a = \dfrac{16}{5}$.

*Nhận xét.* Các bạn Nguyễn Hùng Cường (Nhơn Mỹ, An Nhơn, Bình Định), Hoàng Minh Dũng (Đồng Hới, Quảng Bình), Nguyễn Minh Thư (THPT chuyên Bảo Lộc, Lâm Đồng) cùng đóng góp một cách giải tương tự như cách 2 trong lời giải trên. Xin hoan nghênh các bạn.

*Như Hoàng*

---

## BÀI TẬP ĐỀ NGHỊ

*Sau đây là bài tập đề nghị. Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31/7/2025.*

**BÀI TOÁN 106.** *Các số $1000, 1001, \dots, 2999$ được viết trên một cái bảng. Mỗi lần được phép xóa hai số, chẳng hạn $a$ và $b$ và thay chúng bởi số $\dfrac{1}{2}\min(a; b)$. Sau $1999$ lần thực hiện như vậy trên bảng còn đúng một số $c$. Chứng minh rằng $c < 1$.*

*Khánh Hữu (Hà Nội)*

---

**Thông báo của Tòa soạn:** Theo đề nghị của bộ phận Kinh doanh và Kế toán, do giá giấy và nhân công tăng, Tạp chí *Toán học và Tuổi trẻ* điều chỉnh giá bìa từ $18\,000$ đồng/tờ lên $22\,000$ đồng/tờ, bắt đầu áp dụng từ tháng 9 năm 2025.

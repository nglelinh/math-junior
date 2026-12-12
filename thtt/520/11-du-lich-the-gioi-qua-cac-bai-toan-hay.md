---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Bài toán 49 & Bài toán đề nghị 51"
slug: "11-du-lich-the-gioi-qua-cac-bai-toan-hay"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu (Hà Nội)"
issue: 520
month: 10
year: 2020
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/520/11-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Bài toán 49

**Đề bài.** Cho $m, n$ là hai số nguyên dương nguyên tố cùng nhau. Tìm ước chung lớn nhất của $5^m + 7^m$ và $5^n + 7^n$.

**Lời giải** *(theo bạn Ngô Văn Minh Thắng, 12 Toán 1, THPT chuyên Nguyễn Huệ, Hà Nội và bạn Hoàng Ngọc Bảo, 11 Toán 2, THPT chuyên Quốc Học Huế, Thừa Thiên Huế).*

Không mất tính tổng quát, giả sử $m > n$, ta có:
$$5^m + 7^m = (5^n + 7^n)(5^{m-n} + 7^{m-n}) - 5^n 7^{m-n} - 5^{m-n} 7^n.$$

**TH1:** $m < 2n$. Ta có:
$$5^m + 7^m = (5^n + 7^n)(5^{m-n} + 7^{m-n}) - 5^{m-n} 7^{m-n}(5^{2n-m} + 7^{2n-m}).$$
Theo thuật toán Euclid, ta có:
$$(5^m + 7^m, 5^n + 7^n) = \left(5^{m-n} 7^{m-n}(5^{2n-m} + 7^{2n-m}), 5^n + 7^n\right) = (5^{2n-m} + 7^{2n-m}, 5^n + 7^n)$$
(vì $(5^{m-n} 7^{m-n}, 5^n + 7^n) = 1$).

**TH2:** $m > 2n$. Ta có:
$$5^m + 7^m = (5^n + 7^n)(5^{m-n} + 7^{m-n}) - 5^n 7^n(5^{m-2n} + 7^{m-2n}).$$
Tương tự như trên, theo thuật toán Euclid, ta có:
$$(5^m + 7^m, 5^n + 7^n) = (5^{m-2n} + 7^{m-2n}, 5^n + 7^n).$$

Đặt $(5^m + 7^m, 5^n + 7^n) = a_{m,n}$. Khi đó:
- Nếu $m < 2n$ thì $a_{m,n} = a_{n, 2n-m}$.
- Nếu $m > 2n$ thì $a_{m,n} = a_{n, m-2n}$.

Giả sử $m = 12, n = 5 \Rightarrow m + n = 17$ lẻ và ta có:
$$a_{12,5} \to a_{5,2} \to a_{2,1} \to a_{1,0}.$$
Tổng quát, nếu $m + n$ lẻ thì:
$$a_{m,n} = a_{0,1} = (5^0 + 7^0, 5^1 + 7^1) = 2.$$

Giả sử $m = 13, n = 5 \Rightarrow m + n = 18$ chẵn, ta có:
$$a_{13,5} \to a_{5,3} \to a_{3,1} \to a_{1,1}.$$
Tổng quát, nếu $m + n$ chẵn thì:
$$a_{m,n} = a_{1,1} = (5^1 + 7^1, 5^1 + 7^1) = 12.$$

**Kết luận:**
$$(5^m + 7^m, 5^n + 7^n) = \begin{cases} 12 & \text{nếu } m + n \text{ chẵn} \\ 2 & \text{nếu } m + n \text{ lẻ.} \end{cases}$$
*(Lưu ý bản in ghi đảo hai dòng chẵn/lẻ trong phần Kết luận dù chứng minh ngay phía trên chỉ rõ $m+n$ chẵn cho $12$, $m+n$ lẻ cho $2$.)*

*Nhận xét.* Ngoài lời giải của bạn Thắng và bạn Bảo ở trên, bạn Phan Trung Kiên (10 Toán 1, THPT chuyên Lê Quý Đôn, TP. Vũng Tàu, Bà Rịa – Vũng Tàu) cũng đưa ra một lời giải đúng nhưng lập luận có khác với cách giải trên. — *Như Hoàng (Hà Nội)*

---

## Bài tập đề nghị — Bài toán 51

Sau đây là bài tập đề nghị. Bạn đọc hãy gửi lời giải về Tòa soạn trước ngày 30.11.2020.

**Bài toán 51.** Bốn chữ số cuối của một số chính phương bằng nhau. Chứng minh tất cả các chữ số đó bằng $0$.

— *Khánh Hữu (Hà Nội)*

---

## Math Jokes

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/photos/art11-math-jokes.webp' | relative_url }}" alt="Math Jokes: How do you keep warm in a cold room?">
  <figcaption><em>"How do you keep warm in a cold room?" — "You go to the corner, because it's always 90 degrees."</em></figcaption>
</figure>
